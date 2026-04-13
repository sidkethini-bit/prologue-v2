#!/usr/bin/env python3
"""
Generate TTS MP3 from a voiceover script.

1) If ELEVENLABS_API_KEY is set: ElevenLabs REST API (Brian by default).
2) Else: legacy Perplexity internal API (pplx.python.sdks.llm_api), if installed.

Usage: python3 generate_tts.py <base64_encoded_script>
Stdout on success: PATH:/path/to/audio.mp3
"""
from __future__ import annotations

import asyncio
import base64
import hashlib
import json
import os
import re
import shutil
import ssl
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

script_b64 = sys.argv[1]
script_text = base64.b64decode(script_b64).decode("utf-8").strip()

if not script_text:
    print("Empty script", file=sys.stderr)
    sys.exit(1)

# Cache by content hash + pacing mode
_pacing_tag = os.environ.get("PROLOGUE_TTS_PACING", "standard").strip().lower()
cache_key = hashlib.md5(f"{_pacing_tag}:{script_text}".encode()).hexdigest()[:12]
AUDIO_DIR = Path(__file__).parent.parent / "media" / "tts_cache"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)
audio_path = AUDIO_DIR / f"{cache_key}.mp3"

if audio_path.exists():
    print(f"PATH:{audio_path}")
    sys.exit(0)

# ElevenLabs: Brian premade voice (override with ELEVENLABS_VOICE_ID)
DEFAULT_VOICE_ID = "nPczCjzI2devNBz1zQrb"
MAX_CHARS_PER_REQUEST = 4200


def tts_ssl_context() -> ssl.SSLContext:
    """
    TLS context for ElevenLabs HTTPS. Python does not use Node's NODE_USE_SYSTEM_CA.
    If your network does SSL inspection, point one of the env vars below at your org PEM.
    """
    insecure = (os.environ.get("PROLOGUE_INSECURE_TTS_SSL") or "").strip().lower()
    if insecure in ("1", "true", "yes"):
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        print("TTS SSL: PROLOGUE_INSECURE_TTS_SSL set — certificate verification disabled", file=sys.stderr)
        return ctx

    ctx = ssl.create_default_context()
    for env_name in (
        "ELEVENLABS_CA_BUNDLE",
        "NODE_EXTRA_CA_CERTS",
        "SSL_EXTRA_CA_CERTS",
        "REQUESTS_CA_BUNDLE",
        "SSL_CERT_FILE",
    ):
        raw = os.environ.get(env_name)
        if not raw:
            continue
        ca_path = raw.strip().strip('"').strip("'")
        if not ca_path or not os.path.isfile(ca_path):
            continue
        try:
            ctx.load_verify_locations(cafile=ca_path)
            print(f"TTS SSL: using CA bundle from {env_name}={ca_path}", file=sys.stderr)
            return ctx
        except ssl.SSLError as exc:
            print(f"TTS SSL: could not load {ca_path}: {exc}", file=sys.stderr)
    return ctx


def inject_pauses(text: str) -> str:
    """Convert written pause cues (ellipses, em-dashes) into ElevenLabs break tags."""
    text = re.sub(r"\.\.\.+", ' <break time="0.6s" /> ', text)
    text = re.sub(r"\s*[—–]\s*", ' <break time="0.35s" /> ', text)
    text = re.sub(r"\?\s+", '? <break time="0.4s" /> ', text)
    text = re.sub(r"\s{2,}", " ", text)
    return text.strip()


def chunk_script(text: str, max_len: int = MAX_CHARS_PER_REQUEST) -> list[str]:
    text = text.strip()
    if len(text) <= max_len:
        return [text]
    parts: list[str] = []
    buf = ""
    for sentence in re.split(r"(?<=[.!?])\s+", text):
        if not sentence:
            continue
        candidate = (buf + " " + sentence).strip() if buf else sentence
        if len(candidate) <= max_len:
            buf = candidate
        else:
            if buf:
                parts.append(buf)
            if len(sentence) <= max_len:
                buf = sentence
            else:
                for i in range(0, len(sentence), max_len):
                    parts.append(sentence[i : i + max_len])
                buf = ""
    if buf:
        parts.append(buf)
    return parts if parts else [text[:max_len]]


def elevenlabs_synthesize_chunk(api_key: str, voice_id: str, model_id: str, text: str) -> bytes:
    pacing = os.environ.get("PROLOGUE_TTS_PACING", "standard").strip().lower()
    q = "output_format=mp3_44100_128"
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?{q}"
    body: dict = {"text": text, "model_id": model_id}
    if pacing == "instructor":
        body["voice_settings"] = {
            "stability": 0.38,
            "similarity_boost": 0.82,
            "style": 0.42,
            "speed": 0.82,
        }
    payload = json.dumps(body).encode("utf-8")
    req = Request(url, data=payload, method="POST")
    req.add_header("xi-api-key", api_key)
    req.add_header("Content-Type", "application/json")
    req.add_header("Accept", "audio/mpeg")
    try:
        ctx = tts_ssl_context()
        with urlopen(req, timeout=300, context=ctx) as resp:
            body = resp.read()
            if not body:
                raise RuntimeError("Empty audio response from ElevenLabs")
            return body
    except HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")[:800]
        raise RuntimeError(f"ElevenLabs HTTP {e.code}: {detail}") from e
    except URLError as e:
        reason = str(e.reason)
        hint = ""
        if "CERTIFICATE_VERIFY_FAILED" in reason or "SSL" in reason.upper():
            hint = (
                " Set the same PEM you use for Node (e.g. export NODE_EXTRA_CA_CERTS=/path/to/corp-root.pem) "
                "before npm run dev so the Python TTS subprocess inherits it, or set ELEVENLABS_CA_BUNDLE. "
                "Dev-only escape hatch: PROLOGUE_INSECURE_TTS_SSL=1 (disables TLS verification for TTS only)."
            )
        raise RuntimeError(f"ElevenLabs network error: {reason}.{hint}") from e


def ffmpeg_concat_mp3(segment_paths: list[Path], out_path: Path) -> None:
    if len(segment_paths) == 1:
        shutil.move(str(segment_paths[0]), str(out_path))
        return
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".txt", delete=False, encoding="utf-8"
    ) as lst:
        for p in segment_paths:
            ap = p.resolve().as_posix().replace("'", "'\\''")
            lst.write(f"file '{ap}'\n")
        list_path = lst.name
    try:
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                list_path,
                "-c",
                "copy",
                str(out_path),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
    except subprocess.CalledProcessError as e:
        raise RuntimeError(
            f"ffmpeg concat failed: {e.stderr[-500:] if e.stderr else e}"
        ) from e
    finally:
        try:
            os.unlink(list_path)
        except OSError:
            pass


def run_elevenlabs() -> None:
    api_key = (os.environ.get("ELEVENLABS_API_KEY") or "").strip()
    if not api_key:
        raise RuntimeError("ELEVENLABS_API_KEY is not set")

    voice_id = (os.environ.get("ELEVENLABS_VOICE_ID") or DEFAULT_VOICE_ID).strip()
    model_id = (os.environ.get("ELEVENLABS_MODEL_ID") or "eleven_multilingual_v2").strip()
    pacing = os.environ.get("PROLOGUE_TTS_PACING", "standard").strip().lower()

    tts_text = script_text
    if pacing == "instructor":
        tts_text = inject_pauses(tts_text)
    chunks = chunk_script(tts_text)
    if len(chunks) > 1:
        print(f"TTS: splitting into {len(chunks)} ElevenLabs requests", file=sys.stderr)

    tmp_segments: list[Path] = []
    try:
        for i, chunk in enumerate(chunks):
            raw = elevenlabs_synthesize_chunk(api_key, voice_id, model_id, chunk)
            seg = AUDIO_DIR / f"{cache_key}_part{i}.mp3"
            seg.write_bytes(raw)
            tmp_segments.append(seg)

        if len(tmp_segments) == 1:
            tmp_segments[0].replace(audio_path)
        else:
            ffmpeg_concat_mp3(tmp_segments, audio_path)
    finally:
        for p in tmp_segments:
            try:
                if p.exists() and p != audio_path:
                    p.unlink()
            except OSError:
                pass


def run_edge_tts() -> None:
    """Free TTS via Microsoft Edge's online service. No API key required."""
    try:
        import edge_tts
    except ImportError:
        raise ImportError("edge-tts not installed. Install with: pip install edge-tts")

    voice = (os.environ.get("EDGE_TTS_VOICE") or "en-US-GuyNeural").strip()
    pacing = os.environ.get("PROLOGUE_TTS_PACING", "standard").strip().lower()
    rate = "-15%" if pacing == "instructor" else "-5%"

    tts_text = script_text
    if pacing == "instructor":
        tts_text = inject_pauses(tts_text)
    tts_text = re.sub(r'<break[^>]*/?>', ' ', tts_text).strip()

    print(f"TTS (edge-tts): voice={voice}, rate={rate}", file=sys.stderr)
    communicate = edge_tts.Communicate(tts_text, voice, rate=rate)
    asyncio.run(communicate.save(str(audio_path)))


def run_macos_say() -> None:
    """Last-resort TTS using macOS built-in `say` command."""
    if sys.platform != "darwin":
        raise RuntimeError("macOS `say` command only available on Darwin")

    voice = (os.environ.get("MACOS_SAY_VOICE") or "Samantha").strip()
    rate_wpm = "160" if os.environ.get("PROLOGUE_TTS_PACING", "").strip().lower() == "instructor" else "180"

    aiff_path = audio_path.with_suffix(".aiff")
    try:
        subprocess.run(
            ["say", "-v", voice, "-r", rate_wpm, "-o", str(aiff_path), script_text],
            check=True, capture_output=True, text=True, timeout=300,
        )
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(aiff_path), "-codec:a", "libmp3lame", "-q:a", "2", str(audio_path)],
            check=True, capture_output=True, text=True, timeout=120,
        )
    finally:
        if aiff_path.exists():
            try:
                aiff_path.unlink()
            except OSError:
                pass

    print(f"TTS (macOS say): voice={voice}, rate={rate_wpm}wpm", file=sys.stderr)


async def run_pplx_internal() -> bytes:
    from pplx.python.sdks.llm_api import (
        AudioGenParams,
        Client,
        Conversation,
        Identity,
        LLMAPIClient,
        MediaGenParams,
        SamplingParams,
    )

    client = LLMAPIClient()
    convo = Conversation()
    convo.set_single_audio_prompt(script_text)

    result = await client.messages.create(
        model="elevenlabs_tts_v3",
        convo=convo,
        identity=Identity(client=Client.ASI, use_case="webserver_audio_gen"),
        sampling_params=SamplingParams(max_tokens=1),
        media_gen_params=MediaGenParams(
            audio=AudioGenParams(
                voice="brian",
                output_format="mp3_44100_128",
            ),
        ),
    )

    if not result.audios:
        raise RuntimeError("No audio blocks returned from TTS API")

    return base64.b64decode(result.audios[0].b64_data)


def main() -> None:
    backend = (os.environ.get("PROLOGUE_TTS_BACKEND") or "auto").strip().lower()

    if backend == "elevenlabs":
        try:
            run_elevenlabs()
            print(f"PATH:{audio_path}")
            return
        except Exception as e:
            print(f"TTS error (ElevenLabs): {e}", file=sys.stderr)
            sys.exit(1)

    if backend == "edge":
        try:
            run_edge_tts()
            print(f"PATH:{audio_path}")
            return
        except Exception as e:
            print(f"TTS error (edge-tts): {e}", file=sys.stderr)
            sys.exit(1)

    if backend == "macos":
        try:
            run_macos_say()
            print(f"PATH:{audio_path}")
            return
        except Exception as e:
            print(f"TTS error (macOS say): {e}", file=sys.stderr)
            sys.exit(1)

    # Auto mode: try backends in priority order
    # 1. ElevenLabs (if API key set)
    if (os.environ.get("ELEVENLABS_API_KEY") or "").strip():
        try:
            run_elevenlabs()
            print(f"PATH:{audio_path}")
            return
        except Exception as e:
            print(f"TTS warning (ElevenLabs failed, trying next): {e}", file=sys.stderr)

    # 2. edge-tts (free, no API key)
    try:
        run_edge_tts()
        print(f"PATH:{audio_path}")
        return
    except ImportError:
        print("TTS: edge-tts not installed, trying next backend", file=sys.stderr)
    except Exception as e:
        print(f"TTS warning (edge-tts failed, trying next): {e}", file=sys.stderr)

    # 3. pplx internal SDK
    try:
        audio_bytes = asyncio.run(run_pplx_internal())
        with open(audio_path, "wb") as f:
            f.write(audio_bytes)
        print(f"PATH:{audio_path}")
        return
    except ImportError:
        print("TTS: pplx SDK not installed, trying next backend", file=sys.stderr)
    except Exception as e:
        print(f"TTS warning (pplx failed, trying next): {e}", file=sys.stderr)

    # 4. macOS say (last resort)
    if sys.platform == "darwin":
        try:
            run_macos_say()
            print(f"PATH:{audio_path}")
            return
        except Exception as e:
            print(f"TTS warning (macOS say failed): {e}", file=sys.stderr)

    print(
        "TTS error: All backends failed. Options:\n"
        "  1. pip install edge-tts          (free, recommended)\n"
        "  2. Set ELEVENLABS_API_KEY in .env (premium quality)\n"
        "  3. On macOS, `say` command should be available automatically\n"
        "  Force a backend: PROLOGUE_TTS_BACKEND=edge|elevenlabs|macos",
        file=sys.stderr,
    )
    sys.exit(1)


if __name__ == "__main__":
    main()
