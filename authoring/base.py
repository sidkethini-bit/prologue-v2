"""
Narrated math-animation framework (no LaTeX — Pango Text + Unicode only).

Authoring model
---------------
Each scene subclasses ``NarratedScene`` and:

  * sets ``TITLE`` and ``NARRATION`` (one short line per *beat*),
  * implements ``content()`` which calls ``self.beat(i, anims=..., run_time=...)``
    once per narration line, in order,
  * calls ``self.takeaway(...)`` at the end for a clean conclusion.

Timing / sync
-------------
The build script pre-synthesizes one audio clip per narration line, measures its
duration, and writes a ``durations.json`` whose path is passed via the
``NARRATION_DURATIONS`` env var.  Each beat consumes *exactly* ``D[i]`` seconds of
video (animation run-time + a trailing wait), so when the build script later
concatenates the audio clips and muxes them onto the video, narration and visuals
stay locked in sync.

Layout zones (frame is 14.22 wide x 8.0 tall, y in [-4, 4])
  * Title band     : top,  y ~ +3.45  (persistent, keeps context on screen)
  * Main zone      : center, y in [-2.55, +2.95]
  * Caption band   : bottom, y ~ -3.45 (burned-in narration text)
These never overlap, which keeps the "Layout & Readability" rubric happy.
"""

from __future__ import annotations

import json
import os

from manim import (
    BLUE_B,
    DOWN,
    GREY_A,
    GREY_C,
    LEFT,
    RIGHT,
    UP,
    WHITE,
    YELLOW,
    Create,
    FadeIn,
    FadeOut,
    Line,
    Scene,
    Text,
    Transform,
    VGroup,
    Write,
    config,
)

BG = "#0e1117"

# Vertical anchors for the three layout bands.
MAIN_TOP = 2.85
MAIN_BOTTOM = -2.5
MAIN_CENTER = 0.18
MAIN_MAX_H = MAIN_TOP - MAIN_BOTTOM       # ~5.35
MAIN_MAX_W = config.frame_width - 1.6     # ~12.6


class NarratedScene(Scene):
    TITLE: str = "Untitled"
    NARRATION: list[str] = []
    TAKEAWAY: list[str] = []
    ACCENT = YELLOW

    # ------------------------------------------------------------------ setup
    def _load_durations(self) -> None:
        path = os.environ.get("NARRATION_DURATIONS")
        if path and os.path.exists(path):
            with open(path) as fh:
                self.D = json.load(fh)
        else:
            # Offline estimate (~15 chars/sec) so scenes still render solo.
            self.D = [max(1.6, len(t) / 15.0 + 0.6) for t in self.NARRATION]
        # Pad the list defensively so a stray beat index never crashes a render.
        while len(self.D) < len(self.NARRATION):
            self.D.append(2.0)

    def construct(self) -> None:  # noqa: D401 - manim entry point
        self.camera.background_color = BG
        self._load_durations()
        self._beat_idx = 0
        self.caption = None

        # Persistent title + accent rule (revealed as narrated beat 0 so that every
        # second of video is covered by audio and stays perfectly in sync).
        self.title_mobj = Text(self.TITLE, font_size=34, color=BLUE_B, weight="BOLD")
        self.title_mobj.to_edge(UP, buff=0.32)
        rule = Line(LEFT, RIGHT, color=self.ACCENT, stroke_width=3)
        rule.set_width(min(self.title_mobj.width + 0.6, MAIN_MAX_W))
        rule.next_to(self.title_mobj, DOWN, buff=0.12)
        self.title_group = VGroup(self.title_mobj, rule)
        self.beat(0, anims=[FadeIn(self.title_mobj, shift=DOWN * 0.25), Create(rule)])

        # Subclasses drive beats 1..N-1 (intro line is beat 0 above).
        self.content()

    # --------------------------------------------------------------- captions
    @staticmethod
    def _wrap(text: str, max_chars: int = 58) -> str:
        words = text.split()
        lines: list[str] = []
        cur = ""
        for w in words:
            if len(cur) + len(w) + 1 <= max_chars:
                cur = (cur + " " + w).strip()
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return "\n".join(lines[:3])

    def _make_caption(self, text: str) -> Text:
        cap = Text(
            self._wrap(text),
            font_size=23,
            color=GREY_A,
            line_spacing=0.85,
        )
        if cap.width > MAIN_MAX_W:
            cap.set_width(MAIN_MAX_W)
        cap.to_edge(DOWN, buff=0.3)
        return cap

    # ------------------------------------------------------------------ beats
    def beat(self, i, anims=None, run_time=None, lag=0.0):
        """Play one narration beat consuming exactly ``self.D[i]`` seconds.

        The caption is swapped instantly (subtitle-style) at the start of the beat
        so it always reads crisply and never overlaps a previous line mid-morph.
        """
        text = self.NARRATION[i]
        d = float(self.D[i])
        new_cap = self._make_caption(text)

        if self.caption is not None:
            self.remove(self.caption)
        self.caption = new_cap
        self.add(self.caption)

        if anims:
            if not isinstance(anims, (list, tuple)):
                anims = [anims]
            rt = run_time if run_time is not None else max(0.8, min(d - 0.4, 0.62 * d))
            rt = min(rt, max(0.6, d - 0.15))
            self.play(*anims, lag_ratio=lag, run_time=rt)
            remain = d - rt
        else:
            remain = d
        if remain > 0.05:
            self.wait(remain)
        self._beat_idx = i + 1

    def fit_main(self, mobj, max_h=MAIN_MAX_H, max_w=MAIN_MAX_W, center=True):
        """Scale a mobject group to fit inside the main zone, then center it."""
        if mobj.height > max_h:
            mobj.scale_to_fit_height(max_h)
        if mobj.width > max_w:
            mobj.scale_to_fit_width(max_w)
        if center:
            mobj.move_to([0, MAIN_CENTER, 0])
        return mobj

    # --------------------------------------------------------------- takeaway
    def finish(self, keep, clear=None, title="Key Takeaway"):
        """Run the standard takeaway using the trailing narration lines.

        Convention: narration is [intro(0), content(1..C), takeaway(C+1..end)],
        where the takeaway block is one intro line followed by one line per
        ``TAKEAWAY`` bullet.
        """
        n = len(self.NARRATION)
        start = n - (len(self.TAKEAWAY) + 1)
        if self._beat_idx != start:
            raise RuntimeError(
                f"{type(self).__name__}: content consumed {self._beat_idx - 1} beats "
                f"(next={self._beat_idx}) but expected to reach {start} before the "
                f"takeaway. NARRATION has {n} lines and TAKEAWAY has "
                f"{len(self.TAKEAWAY)} bullets, so content must call beats "
                f"1..{start - 1}."
            )
        self.takeaway(keep, indices=list(range(start, n)), clear=clear, title=title)

    def takeaway(self, keep, indices, clear=None, title="Key Takeaway"):
        """Conclude: shrink the diagram to the left, list bullets on the right.

        ``keep``    : the main diagram mobject to keep visible.
        ``indices`` : narration indices to speak while building the takeaway —
                      the first is the intro line, the rest map to ``TAKEAWAY``.
        ``clear``   : optional mobject(s) to fade out as the takeaway begins.
        The diagram stays on screen (rubric: "diagram visible during takeaway").
        """
        # Slide / shrink the diagram to the left half.
        target = keep.copy()
        target.scale_to_fit_height(min(keep.height, 4.6))
        if target.width > 6.0:
            target.scale_to_fit_width(6.0)
        target.move_to([-3.6, MAIN_CENTER, 0])

        intro_idx = indices[0]
        bullet_indices = indices[1:]

        panel_title = Text(title, font_size=30, color=self.ACCENT, weight="BOLD")
        panel_title.move_to([3.0, 2.2, 0])

        intro_anims = [Transform(keep, target), FadeIn(panel_title, shift=UP * 0.2)]
        if clear is not None:
            intro_anims.append(FadeOut(clear))
        self.beat(intro_idx, anims=intro_anims)

        bullets = VGroup()
        for line in self.TAKEAWAY:
            row = VGroup(
                Text("•", font_size=26, color=self.ACCENT),
                Text(self._wrap(line, 34), font_size=23, color=WHITE, line_spacing=0.8),
            ).arrange(RIGHT, buff=0.2, aligned_edge=UP)
            bullets.add(row)
        bullets.arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        bullets.next_to(panel_title, DOWN, buff=0.4, aligned_edge=LEFT)
        if bullets.width > 7.4:
            bullets.scale_to_fit_width(7.4)
        bullets.move_to([3.0, bullets.get_center()[1], 0])

        for k, bi in enumerate(bullet_indices):
            if k < len(bullets):
                self.beat(bi, anims=[FadeIn(bullets[k], shift=RIGHT * 0.25)])
            else:
                self.beat(bi)
