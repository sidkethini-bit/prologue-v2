"""
Manim rendering utility.
Runs a named scene from concepts.py and returns the path to the rendered video.
"""
import subprocess
import sys
import os
import hashlib
from pathlib import Path

SCENES_FILE = Path(__file__).parent / "manim_scenes" / "concepts.py"
OUTPUT_DIR = Path(__file__).parent.parent / "media"
OUTPUT_DIR.mkdir(exist_ok=True)


def render_scene(scene_class_name: str, quality: str = "l") -> dict:
    """
    Render a Manim scene by class name.
    quality: 'l' (low/fast) or 'm' (medium) or 'h' (high)
    Returns dict with 'path' or 'error'.
    """
    # Use a hash-based filename so we can cache renders
    cache_key = hashlib.md5(f"{scene_class_name}-{quality}".encode()).hexdigest()[:8]
    out_dir = OUTPUT_DIR / cache_key

    # Check if already rendered
    existing = list(out_dir.glob("**/*.mp4")) if out_dir.exists() else []
    if existing:
        return {"path": str(existing[0]), "cached": True}

    cmd = [
        sys.executable, "-m", "manim",
        str(SCENES_FILE),
        scene_class_name,
        f"-q{quality}",
        "--output_file", cache_key,
        "--media_dir", str(out_dir),
        "--disable_caching",
        "--no_latex_cleanup",
    ]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=120,
            env={**os.environ, "DISPLAY": ":0"},
        )
        if result.returncode != 0:
            return {"error": result.stderr[-3000:] or result.stdout[-3000:]}

        # Find the rendered mp4
        mp4_files = list(out_dir.glob("**/*.mp4"))
        if not mp4_files:
            return {"error": "Render completed but no mp4 found.\n" + result.stdout}

        return {"path": str(mp4_files[0]), "cached": False}
    except subprocess.TimeoutExpired:
        return {"error": "Render timed out after 120 seconds."}
    except Exception as e:
        return {"error": str(e)}


def render_custom(code: str, scene_class_name: str, quality: str = "l") -> dict:
    """
    Render a custom user-provided Manim scene.
    """
    import tempfile
    cache_key = hashlib.md5(f"{code}-{quality}".encode()).hexdigest()[:8]
    out_dir = OUTPUT_DIR / f"custom_{cache_key}"

    existing = list(out_dir.glob("**/*.mp4")) if out_dir.exists() else []
    if existing:
        return {"path": str(existing[0]), "cached": True}

    # Write code to temp file
    tmp = tempfile.NamedTemporaryFile(suffix=".py", delete=False, mode="w")
    tmp.write("from manim import *\nimport numpy as np\n")
    tmp.write(code)
    tmp.close()

    cmd = [
        sys.executable, "-m", "manim",
        tmp.name,
        scene_class_name,
        f"-q{quality}",
        "--output_file", cache_key,
        "--media_dir", str(out_dir),
        "--disable_caching",
    ]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=180,
            env={**os.environ, "DISPLAY": ":0"},
        )
        os.unlink(tmp.name)

        if result.returncode != 0:
            return {"error": result.stderr[-3000:] or result.stdout[-3000:]}

        mp4_files = list(out_dir.glob("**/*.mp4"))
        if not mp4_files:
            return {"error": "Render completed but no mp4 found.\n" + result.stdout}

        return {"path": str(mp4_files[0]), "cached": False}
    except subprocess.TimeoutExpired:
        os.unlink(tmp.name)
        return {"error": "Custom render timed out after 180 seconds."}
    except Exception as e:
        return {"error": str(e)}
