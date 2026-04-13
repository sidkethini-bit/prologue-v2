"""
SetsVennDiagramScene — audio-synced version.

Each animation block's run_time matches the corresponding TTS segment duration
so that narration and visuals stay perfectly in sync.

Segment durations (seconds) from edge-tts generation:
  seg_00:  5.50  Intro line 1
  seg_01:  8.57  Intro line 2
  seg_02:  3.17  Show A and B
  seg_03:  5.02  A's elements
  seg_04:  4.49  B's elements
  seg_05:  4.44  Shared elements
  seg_06:  7.22  Intersection concept
  seg_07:  3.62  Intersection result
  seg_08:  6.58  Union concept
  seg_09:  7.66  Union result
  seg_10:  7.68  Complement concept
  seg_11:  6.07  Complement result
  seg_12:  3.89  Summary intro
  seg_13:  8.21  Takeaway
"""
from manim import *

class SetsVennDiagramScene(Scene):

    # Segment durations from TTS (rounded to 2dp)
    D = [5.50, 8.57, 3.17, 5.02, 4.49, 4.44, 7.22, 3.62, 6.58, 7.66, 7.68, 6.07, 3.89, 8.21]

    def construct(self):
        d = self.D

        # ── ACT 1 — INTRO ─────────────────────────────────────────────────
        # seg_00: "Let's explore … sets."
        title = Text("Sets & Venn Diagrams", font_size=48, color=BLUE)
        self.play(Write(title), run_time=2.5)
        self.wait(d[0] - 2.5)

        # seg_01: "A set is simply a collection …"
        subtitle = Text(
            "A collection of distinct objects",
            font_size=28, color=GREY_B,
        ).next_to(title, DOWN, buff=0.4)
        self.play(FadeIn(subtitle, shift=UP * 0.3), run_time=2.0)
        self.wait(d[1] - 2.0)

        self.play(FadeOut(title), FadeOut(subtitle), run_time=0.8)

        # ── ACT 2 — SETUP ─────────────────────────────────────────────────
        circle_a = Circle(radius=1.6, color=BLUE, stroke_width=3).shift(LEFT * 1.1)
        circle_b = Circle(radius=1.6, color=RED, stroke_width=3).shift(RIGHT * 1.1)
        label_a = Text("A", font_size=36, color=BLUE).next_to(circle_a, UP + LEFT, buff=0.1)
        label_b = Text("B", font_size=36, color=RED).next_to(circle_b, UP + RIGHT, buff=0.1)

        # seg_02: "Here are two sets, A and B."
        self.play(
            Create(circle_a), Create(circle_b),
            FadeIn(label_a), FadeIn(label_b),
            run_time=2.5,
        )
        self.wait(d[2] - 2.5)

        # seg_03: "Set A contains 1, 2, 3, 4."
        elems_a_only = VGroup(
            MathTex("1", font_size=34).move_to(circle_a.get_center() + LEFT * 0.7 + UP * 0.3),
            MathTex("2", font_size=34).move_to(circle_a.get_center() + LEFT * 0.6 + DOWN * 0.3),
        )
        elems_shared = VGroup(
            MathTex("3", font_size=34).move_to(UP * 0.25),
            MathTex("4", font_size=34).move_to(DOWN * 0.25),
        )
        self.play(FadeIn(elems_a_only, shift=UP * 0.2), FadeIn(elems_shared, shift=UP * 0.2), run_time=2.0)
        self.wait(d[3] - 2.0)

        # seg_04: "Set B contains 3, 4, 5, 6."
        elems_b_only = VGroup(
            MathTex("5", font_size=34).move_to(circle_b.get_center() + RIGHT * 0.7 + UP * 0.3),
            MathTex("6", font_size=34).move_to(circle_b.get_center() + RIGHT * 0.6 + DOWN * 0.3),
        )
        self.play(FadeIn(elems_b_only, shift=UP * 0.2), run_time=2.0)
        self.wait(d[4] - 2.0)

        # seg_05: "Notice they share 3 and 4 …"
        highlight_shared = SurroundingRectangle(elems_shared, color=YELLOW, buff=0.15, corner_radius=0.1)
        self.play(Create(highlight_shared), run_time=1.5)
        self.wait(d[5] - 1.5)
        self.play(FadeOut(highlight_shared), run_time=0.5)

        # ── ACT 3 — INTERSECTION ──────────────────────────────────────────
        # seg_06: "First, intersection …"
        int_label = MathTex(r"A \cap B", font_size=42, color=YELLOW).to_edge(UP, buff=0.5)
        int_desc = Text("Elements in both A and B", font_size=24, color=GREY_B).next_to(int_label, DOWN, buff=0.2)

        i_region = Intersection(circle_a, circle_b, color=YELLOW, fill_opacity=0.35, stroke_width=0)
        self.play(
            FadeIn(int_label), FadeIn(int_desc),
            FadeIn(i_region),
            run_time=3.0,
        )
        self.wait(d[6] - 3.0)

        # seg_07: "So the intersection is just 3 and 4."
        int_result = MathTex(r"A \cap B = \{3, 4\}", font_size=36, color=YELLOW).to_edge(DOWN, buff=0.6)
        self.play(Write(int_result), run_time=2.0)
        self.wait(d[7] - 2.0)

        self.play(
            FadeOut(i_region), FadeOut(int_label), FadeOut(int_desc), FadeOut(int_result),
            run_time=0.8,
        )

        # ── ACT 4 — UNION ────────────────────────────────────────────────
        # seg_08: "Next, union …"
        un_label = MathTex(r"A \cup B", font_size=42, color=GREEN).to_edge(UP, buff=0.5)
        un_desc = Text("Elements in A or B (or both)", font_size=24, color=GREY_B).next_to(un_label, DOWN, buff=0.2)

        u_region_a = circle_a.copy().set_fill(GREEN, opacity=0.25).set_stroke(width=0)
        u_region_b = circle_b.copy().set_fill(GREEN, opacity=0.25).set_stroke(width=0)

        self.play(
            FadeIn(un_label), FadeIn(un_desc),
            FadeIn(u_region_a), FadeIn(u_region_b),
            run_time=3.0,
        )
        self.wait(d[8] - 3.0)

        # seg_09: "That gives us 1–6 …"
        un_result = MathTex(r"A \cup B = \{1, 2, 3, 4, 5, 6\}", font_size=36, color=GREEN).to_edge(DOWN, buff=0.6)
        self.play(Write(un_result), run_time=2.5)
        self.wait(d[9] - 2.5)

        self.play(
            FadeOut(u_region_a), FadeOut(u_region_b),
            FadeOut(un_label), FadeOut(un_desc), FadeOut(un_result),
            run_time=0.8,
        )

        # ── ACT 5 — COMPLEMENT ───────────────────────────────────────────
        # seg_10: "Finally, complement …"
        u_rect = Rectangle(width=8, height=5, color=WHITE, stroke_width=2)
        u_label = Text("U", font_size=30, color=WHITE).move_to(u_rect.get_corner(UL) + DR * 0.3)
        u_elems = VGroup(
            MathTex("7", font_size=30).move_to(LEFT * 3.2 + UP * 1.5),
            MathTex("8", font_size=30).move_to(RIGHT * 3.2 + UP * 1.5),
            MathTex("9", font_size=30).move_to(LEFT * 3.2 + DOWN * 1.5),
            MathTex("10", font_size=30).move_to(RIGHT * 3.2 + DOWN * 1.5),
        )

        comp_label = MathTex(r"A^c", font_size=42, color=ORANGE).to_edge(UP, buff=0.3)
        comp_desc = Text("Everything in U not in A", font_size=24, color=GREY_B).next_to(comp_label, DOWN, buff=0.15)

        self.play(
            Create(u_rect), FadeIn(u_label), FadeIn(u_elems),
            FadeIn(comp_label), FadeIn(comp_desc),
            run_time=3.5,
        )
        self.wait(d[10] - 3.5)

        # seg_11: "The complement of A is everything … outside the blue circle."
        comp_region = Difference(u_rect, circle_a, color=ORANGE, fill_opacity=0.25, stroke_width=0)
        self.play(FadeIn(comp_region), run_time=2.5)
        self.wait(d[11] - 2.5)

        self.play(
            FadeOut(comp_region), FadeOut(u_rect), FadeOut(u_label), FadeOut(u_elems),
            FadeOut(comp_label), FadeOut(comp_desc),
            run_time=0.8,
        )

        # ── ACT 6 — SUMMARY & TAKEAWAY ───────────────────────────────────
        # Clear the Venn diagram to make room for summary
        self.play(
            FadeOut(circle_a), FadeOut(circle_b),
            FadeOut(label_a), FadeOut(label_b),
            FadeOut(elems_a_only), FadeOut(elems_b_only), FadeOut(elems_shared),
            run_time=0.8,
        )

        # seg_12: "Here's a quick summary …"
        summary_title = Text("Summary", font_size=40, color=BLUE).to_edge(UP, buff=0.6)
        rows = VGroup(
            MathTex(r"A \cap B", r"\;\text{— elements in \textbf{both}}", font_size=32),
            MathTex(r"A \cup B", r"\;\text{— elements in \textbf{either}}", font_size=32),
            MathTex(r"A^c", r"\;\text{— elements \textbf{not} in } A", font_size=32),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT).next_to(summary_title, DOWN, buff=0.5)
        rows[0][0].set_color(YELLOW)
        rows[1][0].set_color(GREEN)
        rows[2][0].set_color(ORANGE)

        self.play(FadeIn(summary_title), run_time=1.0)
        per_row_time = (d[12] - 1.0) / 3
        for row in rows:
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=per_row_time)

        # seg_13: "Intersection means both …" — final takeaway
        takeaway = Text(
            "Venn diagrams make abstract relationships\nvisual and intuitive.",
            font_size=26, color=GREY_A, line_spacing=1.3,
        ).to_edge(DOWN, buff=0.7)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.5)
        self.wait(d[13] - 2.5)

        self.play(FadeOut(VGroup(summary_title, rows, takeaway)), run_time=1.0)
        self.wait(0.5)
