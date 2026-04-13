#!/usr/bin/env python3
"""
Extract keyframes from all batch-library entries matching a topic filter.
Saves frames to each entry's frames/ subdirectory for agent visual inspection.

Usage:
  python3 scripts/batch_validate_keyframes.py geometry     # all geometry entries
  python3 scripts/batch_validate_keyframes.py              # all entries
  python3 scripts/batch_validate_keyframes.py --ids 26,27  # specific IDs
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BATCH_LIB = ROOT / "media" / "batch-library"


def get_duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)],
        capture_output=True, text=True,
    ).stdout.strip()
    return float(out) if out else 0.0


def extract_frames(video: Path, frames_dir: Path, num_frames: int = 8) -> int:
    frames_dir.mkdir(parents=True, exist_ok=True)
    for old in frames_dir.glob("frame_*.png"):
        old.unlink()

    dur = get_duration(video)
    if dur <= 0:
        return 0

    interval = max(1, int(dur / num_frames))
    pattern = str(frames_dir / "frame_%02d.png")

    subprocess.run([
        "ffmpeg", "-v", "error", "-i", str(video),
        "-vf", f"fps=1/{interval},scale=640:-2",
        "-frames:v", str(num_frames), pattern
    ], check=True, capture_output=True)

    return len(list(frames_dir.glob("frame_*.png")))


def main():
    args = sys.argv[1:]
    topic_filter = None
    id_filter = None

    for arg in args:
        if arg.startswith("--ids"):
            continue
        if args and args[0] == "--ids":
            id_filter = set()
            idx = args.index("--ids")
            if idx + 1 < len(args):
                id_filter = {int(x) for x in args[idx + 1].split(",")}
            break
        topic_filter = arg.lower()

    if "--ids" in args:
        idx = args.index("--ids")
        if idx + 1 < len(args):
            id_filter = {int(x) for x in args[idx + 1].split(",")}

    dirs = sorted(BATCH_LIB.iterdir())
    entries = []

    for d in dirs:
        if not d.is_dir():
            continue
        video = d / "animation.mp4"
        if not video.exists():
            continue

        name = d.name
        parts = name.split("-", 1)
        entry_id = int(parts[0]) if parts[0].isdigit() else 0
        entry_topic = parts[1] if len(parts) > 1 else ""

        if topic_filter and topic_filter not in entry_topic:
            continue
        if id_filter and entry_id not in id_filter:
            continue

        entries.append((d, entry_id, entry_topic, video))

    print(f"Extracting keyframes for {len(entries)} entries...")
    print()

    for i, (d, eid, etopic, video) in enumerate(entries):
        frames_dir = d / "frames"
        dur = get_duration(video)
        count = extract_frames(video, frames_dir)

        meta_path = d / "metadata.json"
        score = 0
        if meta_path.exists():
            score = json.load(open(meta_path)).get("score", 0)

        print(f"  [{i+1:3d}/{len(entries)}] {d.name:20s}  score={score:3d}  dur={dur:5.1f}s  frames={count}")

    print(f"\nDone. {len(entries)} entries processed.")
    print("Frames saved to <entry>/frames/frame_01.png .. frame_08.png")


if __name__ == "__main__":
    main()
