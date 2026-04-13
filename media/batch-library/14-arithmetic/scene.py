from manim import *

class PercentChangeScene(Scene):
    D = [7.18, 7.44, 6.89, 8.14, 8.86, 8.06, 6.36]

    def construct(self):
        d = self.D

        title = Text("Percent Increase & Decrease", font_size=40, color=BLUE)
        self.play(Write(title), run_time=2.5)
        self.wait(d[0] - 2.5)
        self.play(FadeOut(title), run_time=0.5)

        # seg_01: "$100, +20%"
        bar = Rectangle(width=1.5, height=3, color=GREEN, fill_opacity=0.5, stroke_width=2).shift(LEFT * 2 + DOWN * 0.5)
        bar_label = MathTex(r"\$100", font_size=30).next_to(bar, DOWN, buff=0.2)
        pct_label = Text("+20%", font_size=28, color=GREEN).to_edge(UP, buff=0.5)
        calc = MathTex(r"20\% \times 100 = 20", font_size=28, color=GREEN).next_to(pct_label, DOWN, buff=0.2)
        self.play(Create(bar), Write(bar_label), run_time=2.0)
        self.play(FadeIn(pct_label), Write(calc), run_time=2.5)
        self.wait(d[1] - 4.5)
        self.wait(0.5)

        # seg_02: "New price: $120"
        grow = Rectangle(width=1.5, height=0.6, color=GREEN, fill_opacity=0.3, stroke_width=2)
        grow.next_to(bar, UP, buff=0)
        new_bar = VGroup(bar.copy(), grow)
        new_label = MathTex(r"\$120", font_size=30, color=GREEN).next_to(new_bar, DOWN, buff=0.2)
        self.play(FadeIn(grow), Transform(bar_label, new_label), run_time=2.5)
        self.wait(d[2] - 2.5)

        # seg_03: "Now -20% from $120"
        self.play(FadeOut(pct_label), FadeOut(calc), run_time=0.3)
        bar2 = Rectangle(width=1.5, height=3.6, color=GREEN, fill_opacity=0.5, stroke_width=2).shift(RIGHT * 2 + DOWN * 0.2)
        bar2_label = MathTex(r"\$120", font_size=30).next_to(bar2, DOWN, buff=0.2)
        pct2 = Text("-20%", font_size=28, color=RED).to_edge(UP, buff=0.5)
        calc2 = MathTex(r"20\% \times 120 = 24", font_size=28, color=RED).next_to(pct2, DOWN, buff=0.2)
        self.play(Create(bar2), Write(bar2_label), FadeIn(pct2), Write(calc2), run_time=3.5)
        self.wait(d[3] - 3.8)
        self.wait(0.6)

        # seg_04: "Shrinks to $96"
        shrink_rect = Rectangle(width=1.5, height=0.72, color=RED, fill_opacity=0.3, stroke_width=2)
        shrink_rect.align_to(bar2, UP)
        cross_line = Line(shrink_rect.get_left(), shrink_rect.get_right(), color=RED, stroke_width=3)
        final_label = MathTex(r"\$96", font_size=30, color=RED).next_to(bar2, DOWN, buff=0.2)
        self.play(FadeIn(shrink_rect), Create(cross_line), run_time=2.0)
        self.play(Transform(bar2_label, final_label), run_time=1.5)

        not_equal = MathTex(r"\$96 \neq \$100", font_size=34, color=RED).to_edge(DOWN, buff=0.5)
        self.play(Write(not_equal), run_time=2.5)
        self.wait(d[4] - 6.0)

        # seg_05: "The base changes."
        self.wait(0.8)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        explain = VGroup(
            MathTex(r"+20\% \text{ was on } \$100", font_size=30, color=GREEN),
            MathTex(r"-20\% \text{ was on } \$120", font_size=30, color=RED),
        ).arrange(DOWN, buff=0.5)
        base_note = Text("Different base → different result", font_size=26, color=YELLOW).next_to(explain, DOWN, buff=0.5)
        self.play(Write(explain), run_time=3.0)
        self.play(FadeIn(base_note), run_time=2.0)
        self.wait(d[5] - 5.5)

        # seg_06: takeaway
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        takeaway = Text("Always ask: percent of what?", font_size=34, color=BLUE)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.0)
        self.wait(d[6] - 2.6)
        self.play(FadeOut(takeaway), run_time=0.5)
