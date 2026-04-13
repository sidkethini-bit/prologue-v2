#!/usr/bin/env python3
"""
Helper script called by the Express server to render a named Manim scene.
Usage: python3 render_helper.py <conceptId> <ClassName> <quality>
Prints: PATH:<path_to_mp4>
"""
import sys
import os
import subprocess
from pathlib import Path

concept_id = sys.argv[1]
class_name = sys.argv[2]
quality = sys.argv[3] if len(sys.argv) > 3 else "l"

SCENES_FILE = Path(__file__).parent / "manim_scenes" / "concepts.py"
MEDIA_DIR = Path(__file__).parent.parent / "media" / concept_id
MEDIA_DIR.mkdir(parents=True, exist_ok=True)

cmd = [
    sys.executable, "-m", "manim",
    str(SCENES_FILE),
    class_name,
    f"-q{quality}",
    "--media_dir", str(MEDIA_DIR),
    "--disable_caching",
]

result = subprocess.run(
    cmd,
    capture_output=True,
    text=True,
    env={**os.environ, "DISPLAY": ":0"},
    timeout=120,
)

if result.returncode != 0:
    print(result.stderr[-2000:] or result.stdout[-2000:], file=sys.stderr)
    sys.exit(1)

# Find the mp4
mp4_files = list(MEDIA_DIR.glob("**/*.mp4"))
if not mp4_files:
    print("No mp4 found after render.", file=sys.stderr)
    print(result.stdout, file=sys.stderr)
    sys.exit(1)

print(f"PATH:{mp4_files[0]}")
