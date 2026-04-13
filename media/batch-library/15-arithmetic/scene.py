from manim import *
import numpy as np

class CompoundInterestScene(Scene):
    D = [7.46, 4.61, 6.53, 7.66, 8.06, 5.21, 5.98, 5.11]

    def construct(self):
        d = self.D

        title = Text("Compound Interest", font_size=48, color=BLUE)
        sub = Text("Interest on interest", font_size=28, color=GREY_B).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(sub), run_time=3.0)
        self.wait(d[0] - 3.0)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.5)

        # seg_01: "$1000 at 10%"
        setup = MathTex(r"P = \$1000, \quad r = 10\%", font_size=34, color=YELLOW).to_edge(UP, buff=0.4)
        bar = Rectangle(width=1.2, height=2.0, color=GREEN, fill_opacity=0.5, stroke_width=2).shift(LEFT * 4 + DOWN * 0.5)
        bar_lab = MathTex(r"\$1000", font_size=24).next_to(bar, DOWN, buff=0.15)
        yr0 = Text("Year 0", font_size=18, color=GREY_B).next_to(bar_lab, DOWN, buff=0.1)
        self.play(Write(setup), Create(bar), Write(bar_lab), FadeIn(yr0), run_time=2.5)
        self.wait(d[1] - 2.5)
        self.wait(0.5)

        # seg_02: Year 1: +$100 = $1100
        bars = [(1100, "Year 1", LEFT * 2), (1210, "Year 2", ORIGIN), (1331, "Year 3", RIGHT * 2)]
        b1_height = 2.0 * 1100 / 1000
        b1 = Rectangle(width=1.2, height=b1_height, color=GREEN, fill_opacity=0.5, stroke_width=2)
        b1.shift(bars[0][2] + DOWN * 0.5)
        b1_lab = MathTex(r"\$1100", font_size=24).next_to(b1, DOWN, buff=0.15)
        b1_yr = Text(bars[0][1], font_size=18, color=GREY_B).next_to(b1_lab, DOWN, buff=0.1)
        gain1 = MathTex(r"+\$100", font_size=22, color=GREEN).next_to(b1, RIGHT, buff=0.1)
        self.play(Create(b1), Write(b1_lab), FadeIn(b1_yr), FadeIn(gain1), run_time=3.0)
        self.wait(d[2] - 3.0)

        # seg_03: Year 2: +$110 = $1210
        b2_height = 2.0 * 1210 / 1000
        b2 = Rectangle(width=1.2, height=b2_height, color=GREEN, fill_opacity=0.5, stroke_width=2)
        b2.shift(bars[1][2] + DOWN * 0.5)
        b2_lab = MathTex(r"\$1210", font_size=24).next_to(b2, DOWN, buff=0.15)
        b2_yr = Text(bars[1][1], font_size=18, color=GREY_B).next_to(b2_lab, DOWN, buff=0.1)
        gain2 = MathTex(r"+\$110", font_size=22, color=GREEN).next_to(b2, RIGHT, buff=0.1)
        self.play(Create(b2), Write(b2_lab), FadeIn(b2_yr), FadeIn(gain2), run_time=3.0)
        self.wait(d[3] - 3.0)

        # seg_04: Year 3: +$121 = $1331
        b3_height = 2.0 * 1331 / 1000
        b3 = Rectangle(width=1.2, height=b3_height, color=GREEN, fill_opacity=0.5, stroke_width=2)
        b3.shift(bars[2][2] + DOWN * 0.5)
        b3_lab = MathTex(r"\$1331", font_size=24).next_to(b3, DOWN, buff=0.15)
        b3_yr = Text(bars[2][1], font_size=18, color=GREY_B).next_to(b3_lab, DOWN, buff=0.1)
        gain3 = MathTex(r"+\$121", font_size=22, color=GREEN).next_to(b3, RIGHT, buff=0.1)
        accel = Text("Growth accelerates!", font_size=22, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.play(Create(b3), Write(b3_lab), FadeIn(b3_yr), FadeIn(gain3), run_time=3.0)
        self.play(FadeIn(accel), run_time=2.0)
        self.wait(d[4] - 5.0)
        self.wait(0.8)

        # seg_05: Formula
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        formula = MathTex(r"A = P(1 + r)^t", font_size=48, color=YELLOW)
        self.play(Write(formula), run_time=3.0)
        self.wait(d[5] - 3.5)
        self.wait(0.6)

        # seg_06: After 10 years
        result = MathTex(r"A = 1000 \times (1.1)^{10} = \$2{,}593", font_size=34, color=GREEN).next_to(formula, DOWN, buff=0.6)
        self.play(Write(result), run_time=3.0)
        self.wait(d[6] - 3.0)

        # seg_07: takeaway
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        takeaway = Text("Small amounts grow into large sums", font_size=32, color=BLUE)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.0)
        self.wait(d[7] - 2.6)
        self.play(FadeOut(takeaway), run_time=0.5)
