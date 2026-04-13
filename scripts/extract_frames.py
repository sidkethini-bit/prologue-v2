#!/usr/bin/env python3
"""
Extract keyframes from a batch-library animation for visual validation.

Usage:
  python3 scripts/extract_frames.py <prompt_id> [num_frames]

Outputs PNGs to media/batch-library/<id>-<topic>/frames/frame_01.png ...
Prints the paths so the calling agent can read and inspect them.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BATCH_LIB = ROOT / "media" / "batch-library"


def find_lib_dir(prompt_id: int) -> Path:
    for d in BATCH_LIB.iterdir():
        if d.is_dir() and d.name.split("-")[0].lstrip("0") == str(prompt_id):
            return d
    raise FileNotFoundError(f"No batch-library dir for prompt {prompt_id}")


def extract(prompt_id: int, num_frames: int = 8) -> list[str]:
    lib_dir = find_lib_dir(prompt_id)
    video = lib_dir / "animation.mp4"
    if not video.exists():
        raise FileNotFoundError(f"No animation.mp4 in {lib_dir}")

    frames_dir = lib_dir / "frames"
    frames_dir.mkdir(exist_ok=True)

    for old in frames_dir.glob("frame_*.png"):
        old.unlink()

    dur_out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(video)],
        text=True,
    ).strip()
    duration = float(dur_out)
    interval = max(1, int(duration / num_frames))

    pattern = str(frames_dir / "frame_%02d.png")
    subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(video),
         "-vf", f"fps=1/{interval},scale=640:-2",
         "-frames:v", str(num_frames), pattern],
        check=True,
    )

    paths = sorted(str(p) for p in frames_dir.glob("frame_*.png"))
    print(f"Extracted {len(paths)} frames from {video.name} ({duration:.1f}s, interval={interval}s)")
    for p in paths:
        print(f"  {p}")

    meta_path = lib_dir / "metadata.json"
    if meta_path.exists():
        meta = json.load(open(meta_path))
        print(f"\nPrompt: {meta.get('prompt', '?')}")
        print(f"Topic:  {meta.get('topic', '?')}")

    return paths


if __name__ == "__main__":
    pid = int(sys.argv[1])
    nf = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    extract(pid, nf)
