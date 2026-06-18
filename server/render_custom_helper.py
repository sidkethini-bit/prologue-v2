#!/usr/bin/env python3
"""
Helper script to render a custom Manim scene from user-provided code.
Usage: python3 render_custom_helper.py <ClassName> <base64_code>
"""
import sys
import os
import re
import base64
import tempfile
import subprocess
import hashlib
from pathlib import Path

class_name = sys.argv[1]
code_b64 = sys.argv[2]

code = base64.b64decode(code_b64).decode("utf-8")

# ── Sanitize common AI-generated Manim issues ────────────────────────────────

def sanitize_manim_code(code: str) -> str:
    """
    Fix common mistakes in AI-generated Manim code that cause LaTeX or
    runtime errors. Applied before rendering.
    """
    # 1. Replace \text{...} inside strings with \mathrm{...}.
    code = re.sub(
        r'\\text\{([^}]*)\}',
        lambda m: r'\mathrm{' + m.group(1) + '}',
        code
    )

    # 1b. \mbox{...} -> \mathrm{...} (another common LaTeX-in-MathTex mistake)
    code = re.sub(
        r'\\mbox\{([^}]*)\}',
        lambda m: r'\mathrm{' + m.group(1) + '}',
        code
    )

    # 1c. \textbf{...} -> \mathbf{...}
    code = re.sub(r'\\textbf\{', r'\\mathbf{', code)

    # 1d. \textit{...} -> \mathit{...}
    code = re.sub(r'\\textit\{', r'\\mathit{', code)

    # 2. Replace Dot() with Dot(radius=0.08) — prevents tiny invisible dots
    code = re.sub(r'\bDot\(\)', 'Dot(radius=0.08)', code)

    # 3. axes.get_graph() is deprecated in v0.20 — replace with axes.plot()
    code = re.sub(r'\.get_graph\(', '.plot(', code)

    # 4. get_riemann_rectangles() — replace 'n=' with 'dx='
    code = re.sub(r'get_riemann_rectangles\(([^)]+)\)',
        lambda m: 'get_riemann_rectangles(' + re.sub(r'\bn\s*=\s*(\d+)', lambda n: f'dx={1/int(n.group(1)):.4f}', m.group(1)) + ')',
        code
    )

    # 4b. ShowCreation deprecated in v0.20 — replace with Create
    code = re.sub(r'\bShowCreation\b', 'Create', code)

    # 5. Remove stray "from manim import *" the LLM sometimes adds
    code = re.sub(r'^from manim import \*\s*\n?', '', code, flags=re.MULTILINE)

    # 6. Replace \' (apostrophe accent) in MathTex
    code = re.sub(r"\\\\'", "'", code)

    # 7. Fix move_to(ORIGIN) for Text objects — ORIGIN puts text in center stage,
    #    which is fine for shapes but risky for standalone labels; replace only
    #    when it's clearly a label/text variable (variable name contains 'text',
    #    'label', 'title', 'exp', 'note', 'desc', 'caption').
    #    We DON'T blindly replace all ORIGIN — shapes should stay at center.
    def fix_text_origin(match):
        var = match.group(1).lower()
        text_indicators = ['text', 'label', 'title', 'exp', 'note', 'desc', 'caption', 'intro', 'takeaway']
        if any(ind in var for ind in text_indicators):
            return f'{match.group(1)}.to_edge(DOWN)'
        return match.group(0)
    code = re.sub(r'(\w+)\.move_to\(ORIGIN\)', fix_text_origin, code)

    # 8. Ensure next_to calls have a reasonable buff (prevent text touching shapes)
    #    Replace next_to(obj, DIR) with next_to(obj, DIR, buff=0.3) when buff is missing
    code = re.sub(
        r'\.next_to\(([^,)]+),\s*([A-Z_]+)\)',
        lambda m: f'.next_to({m.group(1)}, {m.group(2)}, buff=0.3)',
        code
    )

    # 9. Cap unreasonably large font sizes that would overflow the screen
    def cap_font_size(match):
        size = int(match.group(1))
        capped = min(size, 52)
        return f'font_size={capped}'
    code = re.sub(r'font_size=(\d+)', cap_font_size, code)

    # 10. Replace FadeIn(obj, UP) / FadeIn(obj, DOWN) which have changed API in v0.20
    #     Old: FadeIn(obj, UP)  ->  New: FadeIn(obj, shift=UP)
    code = re.sub(
        r'FadeIn\(([^,)]+),\s*(UP|DOWN|LEFT|RIGHT|UL|UR|DL|DR)\)',
        lambda m: f'FadeIn({m.group(1)}, shift={m.group(2)})',
        code
    )
    code = re.sub(
        r'FadeOut\(([^,)]+),\s*(UP|DOWN|LEFT|RIGHT|UL|UR|DL|DR)\)',
        lambda m: f'FadeOut({m.group(1)}, shift={m.group(2)})',
        code
    )

    # 11. Fix .arrange(DOWN) / .arrange(UP) without buff — add buff=0.4 to prevent
    #     stacked elements from touching (common in Taylor/Pythagorean VGroup stacks)
    code = re.sub(
        r'\.arrange\((DOWN|UP|LEFT|RIGHT)\)',
        lambda m: f'.arrange({m.group(1)}, buff=0.4)',
        code
    )
    # Also fix arrange(direction, aligned_edge=...) without buff
    code = re.sub(
        r'\.arrange\((DOWN|UP|LEFT|RIGHT),\s*aligned_edge=([A-Z_]+)\)',
        lambda m: f'.arrange({m.group(1)}, aligned_edge={m.group(2)}, buff=0.4)',
        code
    )

    # 12. Prevent Text/MathTex at ORIGIN (zero position) — move_to([0,0,0]) or
    #     move_to(np.array([0,0,0])) for text-like variables
    code = re.sub(
        r'(\w+)\.move_to\(\[0,\s*0,\s*0\]\)',
        fix_text_origin,
        code
    )

    # 13. Fix overlapping labels on Axes: if get_axis_labels is used without position args,
    #     ensure the axes have enough room by scaling down y_length if > 5
    code = re.sub(
        r'y_length\s*=\s*([6-9]|[1-9]\d+)',
        lambda m: 'y_length=5',
        code
    )
    code = re.sub(
        r'x_length\s*=\s*([9]|[1-9]\d+)',
        lambda m: 'x_length=8',
        code
    )

    # 14. Replace Brace(obj, UP) or Brace(obj, DOWN) without buff — add buff
    #     (Braces near formulas can overlap in Taylor series expansion scenes)
    code = re.sub(
        r'Brace\(([^,)]+),\s*(UP|DOWN|LEFT|RIGHT)\)',
        lambda m: f'Brace({m.group(1)}, {m.group(2)}, buff=0.1)',
        code
    )

    # 15. VGroup(...).to_edge(DOWN) with multiple items — ensure scale isn't too large
    #     Replace scale(X) where X > 0.9 on VGroups near edges
    # (handled by font_size cap in rule 9)

    # 16. Fix \quad / \qquad / \text / \mathbf etc. not followed by space when
    #     the next char is a letter (e.g. \quadM → \quad M).  This is a common
    #     LLM mistake that causes "Undefined control sequence" LaTeX errors.
    code = re.sub(
        r'(\\(?:quad|qquad|,|;|!|:))([A-Za-z])',
        r'\1 \2',
        code
    )

    # 17. LaTeX is unavailable — rewrite MathTex/Tex calls to Text so renders succeed.
    code = re.sub(r'\bMathTex\b', 'Text', code)
    code = re.sub(r'(?<![a-zA-Z])Tex\(', 'Text(', code)

    return code


code = sanitize_manim_code(code)

cache_key = hashlib.md5((class_name + code).encode()).hexdigest()[:10]

MEDIA_DIR = Path(__file__).parent.parent / "media" / f"custom_{cache_key}"
MEDIA_DIR.mkdir(parents=True, exist_ok=True)

# Check cache
existing = list(MEDIA_DIR.glob("**/*.mp4"))
if existing:
    print(f"PATH:{existing[0]}")
    sys.exit(0)

# Write user code to temp file
tmp = tempfile.NamedTemporaryFile(suffix=".py", delete=False, mode="w")
tmp.write("from manim import *\nimport numpy as np\n\n")
tmp.write(code)
tmp.close()

cmd = [
    sys.executable, "-m", "manim",
    tmp.name,
    class_name,
    "-qm",
    "--media_dir", str(MEDIA_DIR),
    "--disable_caching",
]

result = subprocess.run(
    cmd,
    capture_output=True,
    text=True,
    env={**os.environ, "DISPLAY": ":0"},
    timeout=180,
)
os.unlink(tmp.name)

if result.returncode != 0:
    print(result.stderr[-2000:] or result.stdout[-2000:], file=sys.stderr)
    sys.exit(1)

mp4_files = list(MEDIA_DIR.glob("**/*.mp4"))
if not mp4_files:
    print("No mp4 after render.", file=sys.stderr)
    sys.exit(1)

print(f"PATH:{mp4_files[0]}")
