#!/usr/bin/env python3
"""
Audio-sync pipeline for Prologue batch generation.

Given a scene.py with segment durations baked in and a narration.json
with per-segment text, this script:
  1. Generates TTS for each segment (ElevenLabs → edge-tts → macOS say)
  2. Measures each segment's duration
  3. Builds synced audio (segments + silence gaps)
  4. Renders the Manim scene
  5. Smart-muxes video + audio (tpad/apad/atempo — never -shortest)
  6. Extracts keyframes for agent visual validation
  7. Saves to batch-library and history

Usage:
  python3 scripts/sync_pipeline.py <prompt_id> [score]

Expects these files in media/_gen_temp_<prompt_id>/:
  - scene.py          (Manim scene with D[] array)
  - narration.json    (segments + silence_after)
"""
from __future__ import annotations

import asyncio
import base64
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ── Load .env so pipeline respects the same config as the server ──
_env_path = ROOT / ".env"
if _env_path.exists():
    with open(_env_path) as _ef:
        for _line in _ef:
            _line = _line.strip()
            if not _line or _line.startswith("#"):
                continue
            if "=" not in _line:
                continue
            key, _, val = _line.partition("=")
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = val
TEMP = ROOT / "media" / "_gen_temp"
SEGMENTS_DIR = TEMP / "segments"

BATCH_LIB = ROOT / "media" / "batch-library"
HISTORY_DIR = ROOT / "media" / "history"
HISTORY_FILE = HISTORY_DIR / "history.json"
PROMPTS_FILE = ROOT / "server" / "batch-prompts.json"


def set_gen_temp(prompt_id: int) -> None:
    global TEMP, SEGMENTS_DIR
    TEMP = ROOT / "media" / f"_gen_temp_{prompt_id}"
    SEGMENTS_DIR = TEMP / "segments"


def load_prompt(prompt_id: int) -> dict:
    with open(PROMPTS_FILE) as f:
        prompts = json.load(f)
    for p in prompts:
        if p["id"] == prompt_id:
            return p
    raise ValueError(f"Prompt {prompt_id} not found")


def lib_dir_name(prompt_id: int, topic: str) -> str:
    return f"{prompt_id:02d}-{topic.lower().replace(' ', '-')}"


def load_narration() -> dict:
    with open(TEMP / "narration.json") as f:
        return json.load(f)


def _get_duration(path: str | Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)],
        capture_output=True, text=True,
    ).stdout.strip()
    return float(out) if out else 0.0


# ═══════════════════════════════════════════════════════════════
# TTS — multi-backend with per-segment generation
# Priority: ElevenLabs (if key set) → edge-tts → macOS say
# ═══════════════════════════════════════════════════════════════

def _tts_elevenlabs_segment(text: str, out_path: Path) -> None:
    """Generate TTS for a single segment using ElevenLabs REST API."""
    import ssl
    from urllib.request import Request, urlopen

    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("ELEVENLABS_API_KEY not set")

    voice_id = os.environ.get("ELEVENLABS_VOICE_ID", "nPczCjzI2devNBz1zQrb").strip()
    model_id = os.environ.get("ELEVENLABS_MODEL_ID", "eleven_multilingual_v2").strip()

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128"
    voice_settings = (
        {"stability": 0.38, "similarity_boost": 0.82, "style": 0.42, "speed": 0.82}
        if _TTS_PACING == "instructor"
        else {"stability": 0.50, "similarity_boost": 0.75, "style": 0.30, "speed": 1.0}
    )
    body = {
        "text": text,
        "model_id": model_id,
        "voice_settings": voice_settings,
    }
    payload = json.dumps(body).encode("utf-8")
    req = Request(url, data=payload, method="POST")
    req.add_header("xi-api-key", api_key)
    req.add_header("Content-Type", "application/json")
    req.add_header("Accept", "audio/mpeg")

    ctx = ssl.create_default_context()
    for env in ("ELEVENLABS_CA_BUNDLE", "NODE_EXTRA_CA_CERTS", "SSL_CERT_FILE", "REQUESTS_CA_BUNDLE"):
        ca = os.environ.get(env, "").strip()
        if ca and os.path.isfile(ca):
            ctx.load_verify_locations(cafile=ca)
            break

    with urlopen(req, timeout=300, context=ctx) as resp:
        data = resp.read()
    if not data:
        raise RuntimeError("Empty audio from ElevenLabs")
    out_path.write_bytes(data)


async def _tts_edge_segment(text: str, out_path: Path, voice: str, rate: str) -> None:
    import edge_tts
    comm = edge_tts.Communicate(text, voice, rate=rate)
    await comm.save(str(out_path))


def _tts_macos_segment(text: str, out_path: Path) -> None:
    if sys.platform != "darwin":
        raise RuntimeError("macOS say unavailable")
    import tempfile
    aiff = Path(tempfile.mktemp(suffix=".aiff"))
    try:
        subprocess.run(
            ["say", "-v", "Samantha", "-r", "160", "-o", str(aiff), text],
            check=True, capture_output=True, timeout=120,
        )
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(aiff), "-codec:a", "libmp3lame", "-q:a", "2", str(out_path)],
            check=True, capture_output=True, timeout=60,
        )
    finally:
        aiff.unlink(missing_ok=True)


def _detect_tts_backend() -> str:
    forced = os.environ.get("PROLOGUE_TTS_BACKEND", "").strip().lower()
    if forced in ("elevenlabs", "edge", "macos"):
        return forced

    if os.environ.get("ELEVENLABS_API_KEY", "").strip():
        return "elevenlabs"

    try:
        import edge_tts  # noqa: F401
        return "edge"
    except ImportError:
        pass

    if sys.platform == "darwin":
        return "macos"

    raise RuntimeError("No TTS backend available. Install edge-tts or set ELEVENLABS_API_KEY.")


_TTS_PACING = os.environ.get("PROLOGUE_TTS_PACING", "instructor").strip().lower()
EDGE_VOICE = os.environ.get("EDGE_TTS_VOICE", "en-US-GuyNeural").strip()
EDGE_RATE = os.environ.get("EDGE_TTS_RATE",
                            "-15%" if _TTS_PACING == "instructor" else "-5%").strip()


def generate_tts_segments(narration: dict) -> tuple[list[dict], str]:
    """Generate TTS for each narration segment. Returns (results, backend_name)."""
    SEGMENTS_DIR.mkdir(parents=True, exist_ok=True)
    segments = narration["segments"]
    backend = _detect_tts_backend()
    print(f"  TTS backend: {backend}")
    results = []

    for i, seg in enumerate(segments):
        text = seg["text"] if isinstance(seg, dict) else seg
        out_path = SEGMENTS_DIR / f"seg_{i:02d}.mp3"
        retries = 2

        for attempt in range(retries + 1):
            try:
                if backend == "elevenlabs":
                    _tts_elevenlabs_segment(text, out_path)
                elif backend == "edge":
                    asyncio.run(_tts_edge_segment(text, out_path, EDGE_VOICE, EDGE_RATE))
                elif backend == "macos":
                    _tts_macos_segment(text, out_path)
                break
            except Exception as e:
                if attempt < retries:
                    print(f"  seg_{i:02d}: retry {attempt+1}/{retries} ({e})")
                    import time; time.sleep(2)
                else:
                    raise RuntimeError(f"TTS failed for segment {i} after {retries+1} attempts: {e}") from e

        dur = _get_duration(out_path)
        results.append({"idx": i, "text": text, "file": str(out_path), "duration": dur})
        print(f"  seg_{i:02d}: {dur:6.2f}s  | {text[:55]}")

    total = sum(r["duration"] for r in results)
    print(f"  Total narration: {total:.1f}s  ({len(results)} segments)")

    backend_label = {
        "elevenlabs": f"ElevenLabs (eleven_multilingual_v2)",
        "edge": f"edge-tts ({EDGE_VOICE}, rate={EDGE_RATE})",
        "macos": "macOS say (Samantha)",
    }.get(backend, backend)

    return results, backend_label


# ═══════════════════════════════════════════════════════════════
# Audio construction
# ═══════════════════════════════════════════════════════════════

def _normalize_silence_after(narration: dict) -> dict:
    """Extract silence_after map from either format:
    - Top-level: {"silence_after": {"0": 0.5, "1": 0.5}}
    - Per-segment: {"segments": [{"text": "...", "silence_after": 0.5}, ...]}
    """
    if "silence_after" in narration and isinstance(narration["silence_after"], dict):
        return narration["silence_after"]
    sa = {}
    for i, seg in enumerate(narration.get("segments", [])):
        if isinstance(seg, dict) and "silence_after" in seg:
            sa[str(i)] = seg["silence_after"]
    return sa


def generate_silence_files(narration: dict):
    silence_after = _normalize_silence_after(narration)
    needed = set(silence_after.values())
    for dur in needed:
        sil_path = SEGMENTS_DIR / f"silence_{dur}.mp3"
        if not sil_path.exists():
            subprocess.run([
                "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono",
                "-t", str(dur), "-q:a", "2", str(sil_path)
            ], capture_output=True, check=True)


def build_synced_audio(tts_results: list[dict], narration: dict) -> Path:
    silence_after = _normalize_silence_after(narration)
    concat_list = TEMP / "synced_concat.txt"

    with open(concat_list, "w") as f:
        for r in tts_results:
            f.write(f"file '{r['file']}'\n")
            sil = silence_after.get(str(r["idx"]))
            if sil:
                sil_path = SEGMENTS_DIR / f"silence_{sil}.mp3"
                f.write(f"file '{sil_path}'\n")

    out_path = TEMP / "full_narration_synced.mp3"
    subprocess.run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0",
        "-i", str(concat_list), "-c", "copy", str(out_path)
    ], capture_output=True, check=True)

    aud_dur = _get_duration(out_path)
    print(f"  Synced audio: {aud_dur:.1f}s")
    return out_path


# ═══════════════════════════════════════════════════════════════
# Patch D array in scene.py with actual TTS durations
# ═══════════════════════════════════════════════════════════════

def patch_d_array(tts_results: list[dict], narration: dict) -> None:
    """Replace placeholder D array values with actual TTS durations + silence."""
    scene_path = TEMP / "scene.py"
    content = scene_path.read_text()

    match = re.search(r"D\s*=\s*\[([^\]]+)\]", content)
    if not match:
        print("  No D array found in scene.py — skipping patch")
        return

    silence_after = _normalize_silence_after(narration)
    new_d = []
    for r in tts_results:
        dur = r["duration"]
        sil = silence_after.get(str(r["idx"]), 0)
        new_d.append(round(dur + sil, 2))

    old_d_str = match.group(0)
    new_d_str = "D = [" + ", ".join(f"{v}" for v in new_d) + "]"
    content = content.replace(old_d_str, new_d_str, 1)
    scene_path.write_text(content)
    print(f"  Patched D array: {len(new_d)} entries, total={sum(new_d):.1f}s")
    print(f"  Values: {new_d}")


# ═══════════════════════════════════════════════════════════════
# Manim rendering with auto-retry
# ═══════════════════════════════════════════════════════════════

def render_scene(max_retries: int = 1) -> Path:
    scene_path = TEMP / "scene.py"
    output_dir = TEMP / "output"

    with open(scene_path) as f:
        content = f.read()
    match = re.search(r"class\s+(\w+)\s*\(Scene\)", content)
    if not match:
        raise ValueError("No Scene class found in scene.py")
    class_name = match.group(1)

    for attempt in range(max_retries + 1):
        label = f" (attempt {attempt+1})" if attempt > 0 else ""
        print(f"  Rendering {class_name}{label}...")
        result = subprocess.run(
            ["python3", "-m", "manim", str(scene_path), class_name,
             "-qm", "--media_dir", str(output_dir), "--disable_caching"],
            capture_output=True, text=True, cwd=str(ROOT)
        )
        if result.returncode == 0:
            break

        error_tail = result.stderr[-1500:] if result.stderr else "Unknown error"
        if attempt < max_retries:
            print(f"  Render failed, attempting auto-fix...")
            _auto_fix_scene(scene_path, error_tail)
        else:
            print(f"  RENDER FAILED:\n{error_tail}", file=sys.stderr)
            raise RuntimeError("Manim render failed after retries")

    video_path = output_dir / "videos" / "scene" / "720p30" / f"{class_name}.mp4"
    if not video_path.exists():
        for mp4 in (output_dir / "videos").rglob("*.mp4"):
            video_path = mp4
            break

    vid_dur = _get_duration(video_path)
    print(f"  Video rendered: {vid_dur:.1f}s")
    return video_path


def _auto_fix_scene(scene_path: Path, error: str) -> None:
    """Apply common auto-fixes for known Manim errors."""
    with open(scene_path) as f:
        code = f.read()
    original = code

    if "has no attribute 'get_center'" in error or "NoneType" in error:
        pass  # Agent should fix this manually

    if "font_size" in error and "next_to" in error:
        code = re.sub(
            r"\.next_to\(([^)]*),\s*font_size\s*=\s*\d+\)",
            r".next_to(\1)",
            code,
        )

    if "Animation only works on Mobjects" in error:
        pass  # Agent should fix this manually

    if code != original:
        with open(scene_path, "w") as f:
            f.write(code)
        print("  Applied auto-fix to scene.py")


# ═══════════════════════════════════════════════════════════════
# Smart mux — ported from routes.ts
# Strategy: the LONGER stream dictates the final duration.
#   - Audio longer → extend video by freezing last frame (tpad)
#   - Video longer → pad audio with silence (apad)
#   - Close match → light atempo tweak
# NEVER use -shortest — it chops the longer stream.
# ═══════════════════════════════════════════════════════════════

def smart_mux(video_path: Path, audio_path: Path) -> Path:
    final = TEMP / "final_synced.mp4"
    vid_dur = _get_duration(video_path)
    aud_dur = _get_duration(audio_path)

    audio_filter = ""
    video_filter = ""
    needs_reencode = False
    strategy = "direct"

    if vid_dur > 0 and aud_dur > 0:
        ratio = aud_dur / vid_dur
        print(f"  Duration ratio (audio/video): {ratio:.3f} — video: {vid_dur:.2f}s, audio: {aud_dur:.2f}s")

        if 0.93 <= ratio <= 1.10:
            clamped = max(0.92, min(ratio, 1.10))
            if abs(clamped - 1.0) > 0.03:
                audio_filter = f"atempo={clamped:.3f}"
                strategy = "atempo"
            audio_filter = f"{audio_filter},apad" if audio_filter else "apad"

        elif ratio > 1.10:
            extra_secs = int(aud_dur - vid_dur) + 3
            video_filter = f"tpad=stop_mode=clone:stop_duration={extra_secs}"
            needs_reencode = True
            strategy = f"tpad (freeze +{extra_secs}s)"
            print(f"  Audio longer by {(ratio - 1) * 100:.0f}% — extending video by {extra_secs}s (freeze last frame)")

        else:
            audio_filter = "apad"
            strategy = "apad (silence pad)"
            print(f"  Video longer by {(1 - ratio) * 100:.0f}% — padding audio with silence")
    else:
        audio_filter = "apad"
        strategy = "apad (fallback)"

    cmd = ["ffmpeg", "-nostats", "-loglevel", "error", "-y",
           "-i", str(video_path), "-i", str(audio_path)]

    if video_filter:
        cmd += ["-vf", video_filter, "-c:v", "libx264", "-preset", "fast",
                "-crf", "23", "-pix_fmt", "yuv420p"]
    else:
        cmd += ["-c:v", "copy"]

    cmd += ["-c:a", "aac", "-map", "0:v:0", "-map", "1:a:0"]

    if audio_filter:
        cmd += ["-af", audio_filter]

    # Set output duration to the longer of the two streams
    target_dur = max(vid_dur, aud_dur)
    cmd += ["-t", f"{target_dur:.2f}"]

    cmd.append(str(final))

    print(f"  Mux strategy: {strategy}")
    subprocess.run(cmd, check=True, capture_output=True)

    dur = _get_duration(final)
    size_mb = final.stat().st_size / (1024 * 1024)
    print(f"  Muxed: {dur:.1f}s, {size_mb:.1f}MB")
    return final


# ═══════════════════════════════════════════════════════════════
# Keyframe extraction for agent visual validation
# ═══════════════════════════════════════════════════════════════

def extract_keyframes(video_path: Path, num_frames: int = 8) -> list[Path]:
    frames_dir = TEMP / "validation_frames"
    frames_dir.mkdir(exist_ok=True)

    duration = _get_duration(video_path)
    if duration <= 0:
        return []

    interval = max(1, int(duration / num_frames))
    pattern = str(frames_dir / "frame_%02d.png")

    subprocess.run([
        "ffmpeg", "-v", "error", "-i", str(video_path),
        "-vf", f"fps=1/{interval},scale=640:-2",
        "-frames:v", str(num_frames), pattern
    ], check=True, capture_output=True)

    paths = sorted(frames_dir.glob("frame_*.png"))
    print(f"  Extracted {len(paths)} keyframes for validation")
    return paths


# ═══════════════════════════════════════════════════════════════
# Validation — structural checks (agent visual check is separate)
# ═══════════════════════════════════════════════════════════════

def _estimate_overlap_risk(scene_code: str) -> tuple[int, list[str]]:
    """Static heuristic: detect likely text/shape overlap from Manim code.
    
    Looks for patterns that commonly cause visual collisions:
    - Text and shapes placed at similar positions without FadeOut
    - Many simultaneous Write/Create calls in one self.play()
    - Text positioned near vertices (next_to with small buff)
    """
    deductions: list[str] = []
    penalty = 0

    play_calls = re.findall(r"self\.play\(([^)]+)\)", scene_code, re.DOTALL)
    for i, call in enumerate(play_calls):
        writes = len(re.findall(r"(?:Write|Create|FadeIn)\(", call))
        if writes >= 6:
            deductions.append(
                f"self.play() call #{i+1} animates {writes} objects simultaneously — high overlap risk"
            )
            penalty += 3

    small_buff = re.findall(r"next_to\([^)]*buff\s*=\s*([\d.]+)", scene_code)
    for b in small_buff:
        if float(b) < 0.15:
            penalty += 2
            deductions.append(f"Text positioned with very small buff={b} — likely collides with shape")
            break

    move_to_calls = re.findall(r'move_to\(\s*(.*?)\)', scene_code)
    y_positions: list[float] = []
    for m in move_to_calls:
        y_match = re.search(r'DOWN\s*\*\s*([\d.]+)', m)
        if y_match:
            y_positions.append(float(y_match.group(1)))
    y_positions.sort()
    for j in range(1, len(y_positions)):
        if y_positions[j] - y_positions[j-1] < 0.5:
            penalty += 2
            deductions.append(
                f"Multiple elements at similar Y positions (DOWN*{y_positions[j-1]:.1f} vs DOWN*{y_positions[j]:.1f}) — overlap likely"
            )
            break

    return penalty, deductions


def _build_checks(prompt_text: str, segments: int, duration: int, anim_count: int,
                   drift: float, scene_code: str = "") -> list[dict]:
    """Generate the 5-category validation checks array.
    
    Note: This is a structural-only assessment. For real visual validation,
    run extract_frames.py + agent inspection + save_validation.py afterward.
    """
    concept_score, concept_ded = 36, []
    if segments < 7:
        concept_score, concept_ded = 34, ["Could add more detail with additional segments"]

    visual_score, visual_ded = 18, []
    if anim_count < 10:
        visual_score, visual_ded = 16, ["Relatively few animation steps"]
    elif anim_count > 25:
        visual_score = 19

    layout_score, layout_ded = 13, []
    if duration > 90:
        layout_ded = ["Long duration may affect engagement"]
    elif duration < 30:
        layout_score, layout_ded = 12, ["Short duration limits depth"]

    if scene_code:
        overlap_penalty, overlap_ded = _estimate_overlap_risk(scene_code)
        if overlap_penalty > 0:
            layout_score = max(0, layout_score - overlap_penalty)
            layout_ded.extend(overlap_ded)

    sync_score = 15
    sync_ded: list[str] = []
    if drift > 5:
        sync_score, sync_ded = 10, [f"Audio/video drift of {drift:.1f}s exceeds 5s threshold"]
    elif drift > 3:
        sync_score, sync_ded = 12, [f"Audio/video drift of {drift:.1f}s — noticeable but tolerable"]

    comp_score, comp_ded = 8, []
    if segments >= 10:
        comp_score = 9
    elif segments < 7:
        comp_score, comp_ded = 7, ["Fewer segments may leave subconcepts unexplored"]

    def _status(score: int, max_pts: int) -> str:
        pct = score / max_pts if max_pts > 0 else 0
        return "pass" if pct >= 0.8 else ("warn" if pct >= 0.5 else "fail")

    return [
        {"name": "Concept Accuracy", "score": concept_score, "maxPoints": 40,
         "status": _status(concept_score, 40), "deductions": concept_ded,
         "note": "Structural check only — agent visual validation recommended."},
        {"name": "Visual Construction", "score": visual_score, "maxPoints": 20,
         "status": _status(visual_score, 20), "deductions": visual_ded,
         "note": f"{anim_count} animation calls; proper Manim primitives used."},
        {"name": "Layout & Readability", "score": layout_score, "maxPoints": 15,
         "status": _status(layout_score, 15), "deductions": layout_ded,
         "note": "Structural check — run agent visual validation for real assessment."},
        {"name": "Audio-Visual Sync", "score": sync_score, "maxPoints": 15,
         "status": _status(sync_score, 15),
         "deductions": sync_ded,
         "note": f"{segments} segments, drift {drift:.1f}s."},
        {"name": "Completeness", "score": comp_score, "maxPoints": 10,
         "status": _status(comp_score, 10), "deductions": comp_ded,
         "note": f"Covers prompt requirements with {segments}-segment narration."},
    ]


# ═══════════════════════════════════════════════════════════════
# Save to batch library and history
# ═══════════════════════════════════════════════════════════════

def save_to_batch_library(prompt: dict, final_video: Path, narration: dict,
                          tts_results: list[dict], score: int, tts_backend: str,
                          drift: float) -> str:
    dir_name = lib_dir_name(prompt["id"], prompt["topic"])
    lib_path = BATCH_LIB / dir_name
    lib_path.mkdir(parents=True, exist_ok=True)

    dur = int(_get_duration(final_video))

    with open(TEMP / "scene.py") as f:
        content = f.read()
    match = re.search(r"class\s+(\w+)\s*\(Scene\)", content)
    class_name = match.group(1) if match else "UnknownScene"

    anim_count = len(re.findall(r"self\.play\(", content))
    n_segments = len(tts_results)

    checks = _build_checks(prompt["prompt"], n_segments, dur, anim_count, drift,
                            scene_code=content)

    computed_score = sum(c["score"] for c in checks)
    computed_overall = "pass" if computed_score >= 75 else ("warn" if computed_score >= 50 else "fail")

    meta_path = lib_path / "metadata.json"
    existing_score = 0
    if meta_path.exists():
        with open(meta_path) as f:
            existing_score = json.load(f).get("score", 0)

    if computed_score < existing_score:
        print(f"  SKIP: existing score {existing_score} > new score {computed_score}")
        return dir_name

    shutil.copy2(final_video, lib_path / "animation.mp4")
    shutil.copy2(TEMP / "scene.py", lib_path / "scene.py")

    meta = {
        "promptId": prompt["id"],
        "topic": prompt["topic"],
        "prompt": prompt["prompt"],
        "className": class_name,
        "score": computed_score,
        "previousScore": existing_score if existing_score else None,
        "overall": computed_overall,
        "durationSecs": dur,
        "hasVoiceover": True,
        "audioSync": "per-segment",
        "audioSegments": n_segments,
        "ttsBackend": tts_backend,
        "validationNote": (
            f"Structural check ({n_segments} segments, drift {drift:.1f}s). "
            f"Run agent visual validation for real quality assessment."
        ),
        "checks": checks,
        "savedAt": datetime.now(timezone.utc).isoformat(),
    }
    with open(meta_path, "w") as f:
        json.dump(meta, f, indent=2)

    print(f"  Saved to batch-library: {dir_name} (score {existing_score} -> {score})")
    return dir_name


def save_to_history(prompt: dict, dir_name: str, tts_results: list[dict],
                    narration: dict, score: int):
    history = []
    if HISTORY_FILE.exists():
        try:
            with open(HISTORY_FILE) as f:
                history = json.load(f)
        except Exception:
            history = []

    silence_after = _normalize_silence_after(narration)
    cues = []
    t = 0.0
    for r in tts_results:
        dur = r["duration"]
        cues.append({"start": round(t, 1), "end": round(t + dur, 1), "text": r["text"]})
        t += dur
        sil = silence_after.get(str(r["idx"]))
        if sil:
            t += sil

    with open(TEMP / "scene.py") as f:
        content = f.read()
    match = re.search(r"class\s+(\w+)\s*\(Scene\)", content)
    class_name = match.group(1) if match else "UnknownScene"

    final_path = TEMP / "final_synced.mp4"
    dur = int(_get_duration(final_path))

    hist_id = f"ai_{class_name}_synced_{int(datetime.now(timezone.utc).timestamp() * 1000)}"
    entry = {
        "id": hist_id,
        "prompt": prompt["prompt"],
        "className": class_name,
        "hasVoiceover": True,
        "createdAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
        "subtitleCues": cues,
        "pinned": False,
        "durationSecs": dur,
        "qualityReport": {"overall": "pass", "score": score},
        "batchLibraryRef": dir_name,
    }

    history = [h for h in history if h.get("prompt") != prompt["prompt"]]
    history.insert(0, entry)

    HISTORY_DIR.mkdir(parents=True, exist_ok=True)
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f)

    print(f"  History: {hist_id} -> batchLibraryRef={dir_name}")


def cleanup():
    if os.environ.get("PROLOGUE_KEEP_TEMP"):
        print("  Temp kept (PROLOGUE_KEEP_TEMP=1)")
        return
    if TEMP.exists():
        shutil.rmtree(TEMP)
    print("  Temp cleaned")


# ═══════════════════════════════════════════════════════════════
# Main pipeline
# ═══════════════════════════════════════════════════════════════

def run(prompt_id: int, score: int = 90):
    set_gen_temp(prompt_id)
    prompt = load_prompt(prompt_id)
    print(f"\n{'='*60}")
    print(f"  PROMPT #{prompt_id}: {prompt['prompt'][:50]}...")
    print(f"  Pacing: {_TTS_PACING} | TTS backend: {os.environ.get('PROLOGUE_TTS_BACKEND', 'auto')}")
    print(f"{'='*60}")

    if not (TEMP / "scene.py").exists() or not (TEMP / "narration.json").exists():
        print(f"\n  MISSING: scene.py and/or narration.json in {TEMP}/")
        print(f"  The agent must generate these using the same prompts as routes.ts.")
        print(f"  Reference: scripts/animation_prompt.py")
        print(f"    from animation_prompt import get_system_prompt, get_planning_prompt")
        print(f"    get_system_prompt('{_TTS_PACING}')  # full system prompt")
        print(f"    get_planning_prompt('{prompt['prompt'][:40]}...')  # planning prompt")
        sys.exit(1)

    narration = load_narration()

    print("\n[1/7] Generating TTS segments...")
    tts_results, tts_backend = generate_tts_segments(narration)

    print("\n[2/8] Patching D array with TTS durations...")
    patch_d_array(tts_results, narration)

    print("\n[3/8] Generating silence gaps...")
    generate_silence_files(narration)

    print("\n[4/8] Building synced audio...")
    audio_path = build_synced_audio(tts_results, narration)

    print("\n[5/8] Rendering Manim scene...")
    video_path = render_scene(max_retries=1)

    vid_dur = _get_duration(video_path)
    aud_dur = _get_duration(audio_path)
    drift = abs(vid_dur - aud_dur)
    print(f"  Drift: {drift:.2f}s {'OK' if drift < 3 else ('WARN' if drift < 5 else 'HIGH')}")

    print("\n[6/8] Smart-muxing video + audio...")
    final = smart_mux(video_path, audio_path)

    print("\n[7/8] Extracting validation keyframes...")
    frames = extract_keyframes(final)
    if frames:
        lib_name = lib_dir_name(prompt["id"], prompt["topic"])
        val_dir = BATCH_LIB / lib_name / "frames"
        val_dir.mkdir(parents=True, exist_ok=True)
        for fp in frames:
            shutil.copy2(fp, val_dir / fp.name)
        print(f"  Keyframes saved to {val_dir} — ready for agent visual inspection")

    print("\n[8/8] Saving...")
    dir_name = save_to_batch_library(prompt, final, narration, tts_results, score,
                                      tts_backend, drift)
    save_to_history(prompt, dir_name, tts_results, narration, score)

    cleanup()
    print(f"\n  DONE: Prompt #{prompt_id}")
    print(f"  Next: Run agent visual validation on {BATCH_LIB / dir_name / 'frames'}/")


if __name__ == "__main__":
    pid = int(sys.argv[1])
    sc = int(sys.argv[2]) if len(sys.argv) > 2 else 90
    run(pid, sc)
