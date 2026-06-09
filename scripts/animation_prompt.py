#!/usr/bin/env python3
"""
Animation generation prompt templates — same instructions used by the server's
routes.ts for LLM-driven generation. When the agent generates Manim code and
narration manually, it should follow these same rules for consistency.

Usage:
  from animation_prompt import get_system_prompt, get_planning_prompt
"""

DURATION_GUIDANCE_INSTRUCTOR = """LET THE CONCEPT DICTATE THE LENGTH — but keep code concise.

Duration guidelines:
  • Simple concept (single formula, one visual): 60–90 seconds
  • Medium concept (a theorem with proof or 2–3 steps): 90–140 seconds
  • Complex concept (multi-step derivation, multiple visuals): 140–180 seconds

The animation should be exactly as long as the concept needs — no more, no less. NEVER rush the ending, but also do NOT pad with unnecessary content.
IMPORTANT: Keep your Manim code DRY. Use loops and helper functions to avoid repetitive code. The code should be under 200 lines.
Pace: ~1.4 words per second for narration."""

DURATION_GUIDANCE_STANDARD = """LET THE CONCEPT DICTATE THE LENGTH — but keep code concise.

Duration guidelines:
  • Simple concept: 45–60 seconds
  • Medium concept: 60–90 seconds
  • Complex concept: 90–120 seconds

The animation should be as long as needed — no more, no less. Keep Manim code DRY and under 150 lines."""

FIVE_ACT_STRUCTURE_INSTRUCTOR = """
ACT 1 — INTRODUCTION (~10% of total)
  • Title card at the TOP of screen (to_edge(UP)), large GOLD font
  • 1–2 sentence plain-English explanation appears BELOW the title
  • self.wait(3) after introducing the concept — let the viewer read

ACT 2 — BUILD INTUITION (~25% of total)
  • Start with the simplest possible version of the idea
  • Show a concrete numerical example first
  • Use labeled diagrams or graphs
  • self.wait(2–3) between each new element — give time to absorb
  • Narrate what each visual element means before moving on
  • Add as many examples as the concept warrants — do NOT artificially limit this section

ACT 3 — CORE ANIMATION (~35% of total)
  • Animate the key mathematical transformation step-by-step
  • Each step: create → label → explain with on-screen text → self.wait(2–3)
  • Use color-coding: BLUE for first object, RED for second, GREEN for result/answer, GOLD for highlights
  • Show intermediate steps, not just final answer
  • After each important step, pause with self.wait(2) for the viewer to process
  • For complex topics, use multiple sub-steps — this is where most of the teaching happens

ACT 4 — FORMULA / SUMMARY (~15% of total)
  • Show the general formula using MathTex
  • Connect it back to the concrete example
  • Highlight key parts of the formula in different colors
  • self.wait(3) so the viewer can study the formula

ACT 5 — CONCLUSION (~15% of total) ← NEVER skip or rush this act
  • KEEP the main diagram/figure visible — do NOT FadeOut the core visual. Only FadeOut
    secondary text (explanations, proof steps, labels that clutter). The viewer should see
    the diagram alongside the takeaway text.
  • If the diagram is complex, scale it down (e.g., .scale(0.6)) and shift it to one side
    to make room for the takeaway text on the other side.
  • Show "Key Takeaway:" header in GOLD at top center
  • Display 1-2 sentence summary of the core concept (positioned to avoid overlapping the diagram)
  • self.wait(3) — let the viewer read the takeaway
  • Show the key formula one final time in the center (if applicable)
  • End with self.wait(5) — the animation MUST hold on the final frame for several seconds
  • The voiceover script MUST have a proper closing sentence (e.g., "And that's the beauty of…", "So remember…")
  • The voiceover MUST finish speaking at least 3 seconds before the animation ends"""

FIVE_ACT_STRUCTURE_STANDARD = """
ACT 1 — INTRODUCTION (~10% of total)
  • Title card at the TOP of screen (to_edge(UP)), large GOLD font
  • 1–2 sentence plain-English explanation appears BELOW the title
  • self.wait(2) after introducing the concept

ACT 2 — BUILD INTUITION (~25% of total)
  • Start with the simplest possible version of the idea
  • Show a concrete numerical example first
  • Use labeled diagrams or graphs
  • self.wait(1–2) between each new element added

ACT 3 — CORE ANIMATION (~35% of total)
  • Animate the key mathematical transformation step-by-step
  • Each step: create → label → explain with on-screen text → wait
  • Use color-coding: BLUE for first object, RED for second, GREEN for result/answer, GOLD for highlights
  • Show intermediate steps, not just final answer

ACT 4 — FORMULA / SUMMARY (~15% of total)
  • Show the general formula using MathTex
  • Connect it back to the concrete example
  • Highlight key parts of the formula in different colors

ACT 5 — CONCLUSION (~15% of total) ← NEVER skip or rush this act
  • KEEP the main diagram/figure visible — do NOT FadeOut the core visual. Only FadeOut
    secondary text (explanations, proof steps, labels that clutter). The viewer should see
    the diagram alongside the takeaway text.
  • If the diagram is complex, scale it down and shift it to one side for the takeaway text.
  • Show "Key Takeaway:" header in GOLD at top center
  • Display 1-2 sentence summary (positioned to avoid overlapping the diagram)
  • self.wait(2) — let the viewer read
  • End with self.wait(4) — the animation MUST hold on the final frame
  • The voiceover MUST have a proper closing sentence and finish speaking before the animation ends"""

LAYOUT_RULES = """
═══════════════════════════════════════════
LAYOUT RULES — CRITICAL — prevents overlaps
═══════════════════════════════════════════
The screen is divided into 3 ZONES. NEVER place objects outside their zone:

  ZONE A — TOP STRIP: y in [3.0, 4.0]
    • Title only: title.to_edge(UP) or title.move_to(UP * 3.5)
    • Max font_size=44 for title, 32 for subtitle
    • CLEAR THIS ZONE before Act 2 with self.play(FadeOut(title))

  ZONE B — CENTER STAGE: y in [-1.5, 2.5]
    • All visual content: axes, shapes, graphs, formulas
    • Axes: use Axes(x_range=[-4,4,1], y_range=[-2,3,1], x_length=7, y_length=4)
    • Leave at least 0.5 unit margin from zone edges

  ZONE C — BOTTOM STRIP: y in [-4.0, -2.0]
    • Explanation text only: explanation.to_edge(DOWN) or explanation.move_to(DOWN * 3)
    • Max font_size=24 for Zone C text
    • Max 45 characters per line. If longer, insert \\n to wrap.
    • Max 2 lines of text in Zone C at any time
    • ALWAYS clear previous explanation before adding new one

OVERLAP PREVENTION:
  • NEVER use move_to(ORIGIN) for text
  • ALWAYS fade out objects before the zone gets crowded
  • After FadeOut(obj), NEVER reference obj again (causes NoneType crash)"""

VISIBILITY_RULES = """
═══════════════════════════════════════════
VISIBILITY RULES
═══════════════════════════════════════════
FONT SIZES:
  • Title: font_size=44 (Zone A)
  • On-screen labels: font_size=28–32
  • MathTex formulas: font_size=36–44
  • Labels on graph points: font_size=24 minimum
  • NEVER use font_size below 22

MATHTEX RULES:
  • Max 6 terms or ~30 characters per expression
  • Split long equations into multiple MathTex objects with .next_to()
  • font_size=32 max for complex MathTex (fractions, roots, subscripts)

TEXT WRAPPING (ALL Text() objects):
  • > 40 chars → MUST insert \\n
  • Titles (Zone A): max 30 chars, font_size=44
  • Labels near shapes: max 20 chars, font_size=28
  • Zone C: max 45 chars/line, max 2 lines, font_size=24
  • NEVER create Text() wider than 12 Manim units

LABEL POSITIONING:
  • Use .next_to(target, direction, buff=0.3) — never smaller
  • Graph point labels: buff=0.4
  • If two labels overlap, stagger vertically with 0.4 unit spacing

HIGHLIGHTING:
  • Filled regions: fill_opacity=0.4+ (ideally 0.5)
  • Shape outlines: stroke_width=3+
  • Dashed lines: stroke_width=2.5+, dash_length=0.15
  • Use CONTRASTING colors for fill vs outline

COLOR CONTRAST:
  • Never YELLOW text on light backgrounds
  • Graph labels: use colors that contrast with curve color"""

GEOMETRIC_RULES = """
═══════════════════════════════════════════
GEOMETRIC PRECISION RULES
═══════════════════════════════════════════
  • Squares on triangle sides: compute positions mathematically, NEVER use .next_to()
  • Compute vertex positions using np.array — never eyeball
  • Right angles: use RightAngle() or Square(side_length=0.25)
  • Venn diagrams: Circle() with explicit center/radius; Intersection() for overlaps
  • Area under curves: ax.get_area(graph, x_range=[a,b]) — not Polygon
  • Number lines: NumberLine() with explicit x_range
  • Coordinate geometry: always Axes() with explicit ranges
  • .scale() shapes BEFORE positioning — scaling after repositioning causes misalignment
  • Triangles: compute vertices from side lengths using trig/Pythagorean theorem"""

GEOMETRY_CONCEPT_RULES = """
═══════════════════════════════════════════
GEOMETRY-SPECIFIC CONCEPT RULES
═══════════════════════════════════════════
These rules encode hard-won lessons from validation failures on geometry animations.
Follow them STRICTLY when generating any Geometry-topic animation.

RIGHT TRIANGLES:
  • The right-angle marker (small square) goes at the vertex with the 90° angle
  • The hypotenuse is ALWAYS opposite the right angle and is the longest side
  • When labeling SOH-CAH-TOA: theta MUST be at an ACUTE angle, NEVER at the 90° vertex
  • Opposite/adjacent are RELATIVE TO THETA: opposite = across from theta,
    adjacent = next to theta but NOT the hypotenuse
  • For Pythagorean theorem squares: the c² square must be on the HYPOTENUSE,
    extending OUTWARD from the triangle (compute outward vector as perpendicular to hypotenuse)
  • 45-45-90: BOTH legs must be equal length; hypotenuse = leg × √2. Use ratio 1:1:√2
  • 30-60-90: sides in ratio 1:√3:2. Shortest side (1) opposite 30°, medium (√3) opposite 60°,
    hypotenuse (2) opposite 90°
  • Geometric mean altitude: right angle at C, altitude CD to hypotenuse AB.
    h = √(p·q) where p=AD, q=DB. Right-angle marker at C, NOT at D

TRIANGLE CENTERS:
  • Centroid: intersection of medians; divides each median 2:1 from vertex
  • Orthocenter: intersection of altitudes. INSIDE for acute triangles,
    AT the right-angle vertex for right triangles, OUTSIDE for obtuse triangles
    CRITICAL: The triangle type drawn MUST match what the narration describes
  • Circumcenter: intersection of perpendicular bisectors. Equidistant from ALL 3 vertices.
    The circumscribed circle passes through all 3 vertices
  • Incenter: intersection of angle bisectors. Equidistant from ALL 3 SIDES.
    Incircle radius r = area / semi-perimeter. The incircle MUST be tangent to all 3 sides
    (touching each side at exactly one point). Compute r from actual triangle dimensions

POLYGON RULES:
  • Interior angle sum = (n-2) × 180°. CRITICAL: n in the formula MUST match the polygon shown.
    Never show n=3 next to a 4-sided polygon
  • Exterior angles always sum to 360° regardless of n
  • Regular polygon: all sides equal, all angles equal
  • The narration-described polygon MUST match the drawn polygon (don't say "triangle" while
    showing a pentagon)

CONGRUENCE AND SIMILARITY:
  • SSS: all 3 sides match → congruent
  • SAS: 2 sides and INCLUDED angle match → congruent
  • ASA: 2 angles and INCLUDED side match → congruent
  • Use FadeOut/FadeIn between tests, NOT Transform, to avoid ghosting artifacts
  • Mark equal sides with tick marks, equal angles with arc marks

CIRCLE THEOREMS:
  • Inscribed angle = half the central angle (when intercepting the same arc)
  • Tangent line ⊥ radius at the point of tangency (show with square corner marker)
  • Two tangents from external point are equal length
  • Power of a point: for intersecting chords PA·PB = PC·PD
  • Label degree values outside arcs to prevent overlap

CONIC SECTIONS:
  • Each label MUST match the actual cross-section shape:
    circle (horizontal cut), ellipse (angled less steep than slant),
    parabola (parallel to slant), hyperbola (steeper than slant, hits both naps)
  • Ellipse: PF1 + PF2 = constant = 2a
  • Parabola (focus-directrix): every point on the curve is equidistant from focus and directrix.
    The equal distances MUST be visually accurate

TRANSFORMATIONS:
  • Reflection MUST flip orientation (clockwise → counterclockwise)
  • Rotation: specify center and angle
  • Dilation: rays from center through each vertex; k>1 enlarges, 0<k<1 shrinks
  • Tessellations: tiles MUST NOT overlap. Valid regular tessellations: triangles, squares, hexagons

COORDINATE GEOMETRY:
  • Axis labels must show correct values — negative numbers must be negative
  • Distance formula: d = √((x₂-x₁)² + (y₂-y₁)²)
  • Midpoint: M = ((x₁+x₂)/2, (y₁+y₂)/2)
  • Position formulas to the side of the graph, not overlapping axis tick labels

3D GEOMETRY:
  • Volume formulas: prism = Bh, pyramid = (1/3)Bh, cylinder = πr²h,
    cone = (1/3)πr²h, sphere = (4/3)πr³
  • Surface area: prism = 2B + Ph, cylinder = 2πr² + 2πrh
  • Euler's formula: V - E + F = 2 (for convex polyhedra)
  • Position counts beside wireframe, not overlapping edges

VISUAL QUALITY:
  • Title must be GOLD color at top (Zone A), not teal, white, or centered in the middle
  • FadeOut all objects before next major step to prevent crowding
  • Every animation must end with a Key Takeaway frame (not blank)
  • All text must be legible: font_size >= 28 for labels, >= 22 minimum
  • Use .next_to() for label positioning, never place labels at hardcoded positions
    that might overlap with shapes
  • Use copy().set_fill(opacity) for fill animations, not direct mutation"""

ENDING_RULES = """
═══════════════════════════════════════════
ENDING AND PACING RULES
═══════════════════════════════════════════
  • Last self.wait() must be self.wait(5) minimum
  • Before final wait: FadeOut secondary text/labels, but KEEP the main diagram visible
  • Show the diagram alongside the takeaway summary — scale down and shift if needed
  • Takeaway text on screen for at least 4 seconds
  • Total self.wait() calls should sum to at least 20% of animation time
  • Between every Create/Write/Transform: self.wait(1) minimum
  • Never chain more than 2 animations without a self.wait()"""

MANIM_TECHNICAL_RULES = """
═══════════════════════════════════════════
MANIM v0.20 TECHNICAL RULES
═══════════════════════════════════════════
1. "from manim import *" and "import numpy as np" are already prepended — do NOT include them
2. class ClassName(Scene): and def construct(self): are required
3. Text() for plain English. MathTex(r"...") for math ONLY — no \\text{} inside MathTex
4. NEVER mix English words into MathTex — use separate Text() objects
5. Colors: BLUE, RED, GREEN, GOLD, YELLOW, WHITE, ORANGE, PURPLE, TEAL
6. Axes: axes = Axes(x_range=[-4,4,1], y_range=[-2,3,1], x_length=7, y_length=4) then axes.plot()
7. DO NOT use: ThreeDScene, Surface, always_redraw, complex ValueTracker updaters
8. ShowCreation is deprecated — use Create()
9. All objects must be added via self.add() or self.play() before being referenced
10. For broad topics, pick ONE key concept and do it deeply
11. For geometric constructions, compute vertex positions with np.array — NEVER use Square().next_to() for rotated shapes
12. When placing labels on animated objects, compute final position BEFORE placing the label"""

VOICEOVER_RULES_INSTRUCTOR = """
═══════════════════════════════════════════
VOICEOVER SCRIPT RULES (Instructor Mode)
═══════════════════════════════════════════
- Write a complete narrator script in plain English (no LaTeX, no symbols)
- Match the animation beat by beat — the audio should sync with what's on screen
- You ARE a warm, thoughtful teacher sitting across from a student. NOT reading a textbook aloud.
- Pace: ~1.4 words per second.
- Add self.wait(2) to self.wait(4) pauses after introducing each new concept.
- After showing a formula or key result, add self.wait(3) so the viewer can read it.

NATURALNESS IS THE #1 PRIORITY:
- Vary sentence length dramatically. Mix short punchy sentences with longer flowing ones.
- Use contractions always: "let's", "we'll", "it's", "that's", "don't", "can't"
- Add thinking pauses with ellipses: "So if we look at this... the pattern becomes clear."
- Use filler words sparingly: "Now,", "So,", "Right?", "See?", "Okay,"
- Ask rhetorical questions: "But wait — what happens if we change this?"
- React to what's on screen: "Look at that!", "Notice something interesting here."
- Vary sentence starters — NEVER begin 3 sentences in a row the same way
- Include brief asides: "— and this is a detail people often miss —"
- Use analogies and metaphors: "Think of it like stacking blocks."
- NEVER use: "In this animation", "As we can see", "It is important to note", "This demonstrates", "We observe that"
- Feel like a one-on-one tutoring session, not a lecture or documentary."""

VOICEOVER_RULES_STANDARD = """
═══════════════════════════════════════════
VOICEOVER SCRIPT RULES (Standard Mode)
═══════════════════════════════════════════
- Write a complete narrator script in plain English (no LaTeX, no symbols)
- Match the animation beat by beat — the audio should sync with what's on screen
- Speak slowly and clearly, as if explaining to a curious 15-year-old
- Pace: ~2.2 words per second
- Be CONCISE. Cut filler phrases. Say what matters directly.
- Use contractions: "let's", "it's", "that's", "don't"."""

COMMON_VOICEOVER_RULES = """
- Use short sentences. Aim for 8-12 words per subtitle cue.
- Include natural pauses via punctuation (commas, periods, ellipses)
- PROPER ENDING: Voiceover MUST end with a proper concluding sentence.
  NEVER end mid-explanation. Last cue must end 3+ seconds before final self.wait().
- Narration length + pauses should be SHORTER than total animation length."""

COMPLETENESS_RULES = """
═══════════════════════════════════════════
COMPLETENESS RULES
═══════════════════════════════════════════
  • Read the prompt carefully. Every concept keyword MUST have a dedicated visual moment.
  • For each sub-concept: show (1) a visual, (2) a label/formula, (3) an explanation text
  • Do NOT skip sub-concepts to save time — extend the animation instead
  • In ACT 4, explicitly reference every sub-concept from the prompt in the summary"""


def get_planning_prompt(prompt: str, feedback: str = "") -> str:
    """Return the 2-pass planning prompt (Pass 1) — same as routes.ts."""
    fb = ""
    if feedback:
        fb = f"\nPrevious attempt had these issues — your plan MUST address them:\n{feedback}"

    return f"""You are a curriculum designer planning a Manim math animation.
Given a topic, produce a detailed animation blueprint as a JSON object with these keys:
- "className": PascalCase scene name ending with "Scene"
- "subconcepts": array of strings listing every sub-concept the prompt requires
- "acts": array of 5 objects, one per act, each with:
  - "act": number (1-5)
  - "title": string
  - "duration_pct": number (percentage of total time)
  - "visuals": array of strings describing each Manim object (be specific: "Circle(radius=1, color=BLUE) at ORIGIN", not just "a circle")
  - "labels": array of strings for on-screen text/MathTex
  - "animations": array of strings describing transitions (e.g., "Write(title)", "Transform(eq1, eq2)")
  - "narration_beats": array of strings — what the narrator says during this act
- "geometric_notes": array of strings with position calculations needed
- "total_duration_estimate": number in seconds
- "color_scheme": object mapping concept roles to colors

Topic: {prompt}
{fb}

Return ONLY the JSON object, no markdown fences."""


def get_system_prompt(pacing: str = "instructor", topic: str = "") -> str:
    """Return the full system prompt — same as routes.ts systemPrompt.

    Args:
        pacing: "instructor" or "standard"
        topic: optional topic name; when "Geometry", appends GEOMETRY_CONCEPT_RULES
    """
    is_instructor = pacing == "instructor"

    duration = DURATION_GUIDANCE_INSTRUCTOR if is_instructor else DURATION_GUIDANCE_STANDARD
    acts = FIVE_ACT_STRUCTURE_INSTRUCTOR if is_instructor else FIVE_ACT_STRUCTURE_STANDARD
    voice = VOICEOVER_RULES_INSTRUCTOR if is_instructor else VOICEOVER_RULES_STANDARD

    topic_rules = ""
    if topic.lower() == "geometry":
        topic_rules = f"\n{GEOMETRY_CONCEPT_RULES}"

    return f"""You are an expert Manim Community (v0.20.1) educator writing clear, visual math animations for classroom use.

TARGET LENGTH — ADAPTIVE:
{duration}
Use self.wait() to control pacing precisely. The animation length should feel natural for the topic.

OUTPUT FORMAT:
Return ONLY a valid JSON object with exactly FOUR keys:
- "className": PascalCase string ending with "Scene"
- "code": string containing the full Python class
- "voiceover": the FULL narration as one continuous plain-English script
- "subtitles": array of {{"start": <number>, "end": <number>, "text": <string>}}

═══════════════════════════════════════════
ANIMATION STRUCTURE — REQUIRED
═══════════════════════════════════════════
Every animation MUST follow this 5-act structure:
{acts}

DO NOT plan to a fixed total. Write the content each act needs, add appropriate self.wait() pauses, and let the total duration emerge naturally.

{LAYOUT_RULES}

{VISIBILITY_RULES}

{COMPLETENESS_RULES}

{GEOMETRIC_RULES}
{topic_rules}

{ENDING_RULES}

{MANIM_TECHNICAL_RULES}

{voice}
{COMMON_VOICEOVER_RULES}"""


def get_enrichment(prompt_id: int) -> str:
    """Load concept-specific guidance for a prompt from the enrichments file.

    Returns the guidance string if found, empty string otherwise.
    """
    import json
    from pathlib import Path
    enrichments_path = Path(__file__).parent / "geometry_enrichments.json"
    if not enrichments_path.exists():
        return ""
    try:
        data = json.loads(enrichments_path.read_text())
        entry = data.get(str(prompt_id), {})
        return entry.get("guidance", "")
    except (json.JSONDecodeError, KeyError):
        return ""


def get_user_prompt(prompt: str, plan_json: str = "", feedback: str = "",
                    prompt_id: int = 0) -> str:
    """Return the user prompt for Pass 2 (code generation).

    Args:
        prompt: the animation prompt text
        plan_json: optional Pass 1 plan JSON
        feedback: optional validation feedback from previous attempt
        prompt_id: optional numeric prompt ID to look up enrichment guidance
    """
    parts = [f"Create a detailed Manim animation for: {prompt}"]

    enrichment = get_enrichment(prompt_id) if prompt_id else ""
    if enrichment:
        parts.append(f"""
═══════════════════════════════════════════
CONCEPT-SPECIFIC GUIDANCE (follow strictly)
═══════════════════════════════════════════
{enrichment}""")

    if plan_json:
        parts.append(f"""
═══════════════════════════════════════════
ANIMATION PLAN (from Pass 1 — follow this closely)
═══════════════════════════════════════════
{plan_json}""")

    if feedback:
        parts.append(f"""
═══════════════════════════════════════════
CRITICAL FIXES REQUIRED
═══════════════════════════════════════════
A previous attempt was reviewed and scored poorly. Fix ALL of these:
{feedback}
Do NOT repeat these mistakes.""")

    return "\n".join(parts)


def get_fix_prompt() -> str:
    """Return the system prompt for auto-fixing crashed Manim code."""
    return """You are a Manim v0.20 expert. The user's code crashed during rendering. Fix the bug and return ONLY the corrected JSON with the same four keys: className, code, voiceover, subtitles. Do NOT change the voiceover or subtitles — only fix the Python code. Keep the code concise (under 200 lines).

COMMON FIXES:
- 'NoneType' has no attribute 'get_center': you called .get_center() on an object that was already FadeOut'd. Save the position BEFORE fading out.
- After FadeOut(obj), NEVER reference obj again.
- After Transform(a, b), the live object is 'a', not 'b'.

Return ONLY the JSON object, no markdown fences."""


if __name__ == "__main__":
    import sys
    mode = sys.argv[1] if len(sys.argv) > 1 else "system"
    pacing = sys.argv[2] if len(sys.argv) > 2 else "instructor"

    if mode == "system":
        print(get_system_prompt(pacing))
    elif mode == "planning":
        print(get_planning_prompt("Example: Prove the Pythagorean theorem"))
    elif mode == "fix":
        print(get_fix_prompt())
    else:
        print(f"Usage: {sys.argv[0]} [system|planning|fix] [instructor|standard]")
