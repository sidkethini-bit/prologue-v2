from manim import *

class FractionAdditionScene(Scene):
    D = [6.50, 6.00, 5.23, 7.75, 6.07, 5.04, 5.23, 7.51]

    def construct(self):
        d = self.D

        title = Text("Fraction Addition", font_size=44, color=BLUE)
        sub = Text("Using Area Models", font_size=28, color=GREY_B).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(sub), run_time=2.5)
        self.wait(d[0] - 2.5)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.5)

        # seg_01: "1/2 as a rectangle"
        half_label = MathTex(r"\frac{1}{2}", font_size=40, color=BLUE).shift(LEFT * 3.5 + UP * 2)
        half_rect = VGroup(
            Rectangle(width=1.5, height=2, color=WHITE, stroke_width=2, fill_color=BLUE, fill_opacity=0.4).shift(LEFT * 4.25),
            Rectangle(width=1.5, height=2, color=WHITE, stroke_width=2).shift(LEFT * 2.75),
        ).shift(DOWN * 0.3)
        self.play(FadeIn(half_label), Create(half_rect), run_time=3.0)
        self.wait(d[1] - 3.0)

        # seg_02: "1/3 split into three"
        third_label = MathTex(r"\frac{1}{3}", font_size=40, color=RED).shift(RIGHT * 3.5 + UP * 2)
        third_rect = VGroup(
            Rectangle(width=1.0, height=2, color=WHITE, stroke_width=2, fill_color=RED, fill_opacity=0.4).shift(RIGHT * 2.5),
            Rectangle(width=1.0, height=2, color=WHITE, stroke_width=2).shift(RIGHT * 3.5),
            Rectangle(width=1.0, height=2, color=WHITE, stroke_width=2).shift(RIGHT * 4.5),
        ).shift(DOWN * 0.3)
        self.play(FadeIn(third_label), Create(third_rect), run_time=2.5)
        self.wait(d[2] - 2.5)
        self.wait(0.6)

        # seg_03: "Common denominator of 2 and 3 is 6."
        lcd_label = MathTex(r"\text{LCD} = 6", font_size=36, color=YELLOW).to_edge(UP, buff=0.3)
        self.play(Write(lcd_label), run_time=2.0)
        self.wait(d[3] - 2.0)

        # seg_04: "1/2 = 3/6, 1/3 = 2/6"
        self.play(*[FadeOut(m) for m in [half_rect, third_rect, half_label, third_label]], run_time=0.5)
        sixths_left = VGroup()
        for i in range(6):
            r = Rectangle(width=0.5, height=2, color=WHITE, stroke_width=1,
                          fill_color=BLUE if i < 3 else GREY_E,
                          fill_opacity=0.4 if i < 3 else 0.1)
            sixths_left.add(r)
        sixths_left.arrange(RIGHT, buff=0).shift(LEFT * 3 + DOWN * 0.3)
        left_eq = MathTex(r"\frac{1}{2} = \frac{3}{6}", font_size=30, color=BLUE).next_to(sixths_left, DOWN, buff=0.3)

        sixths_right = VGroup()
        for i in range(6):
            r = Rectangle(width=0.5, height=2, color=WHITE, stroke_width=1,
                          fill_color=RED if i < 2 else GREY_E,
                          fill_opacity=0.4 if i < 2 else 0.1)
            sixths_right.add(r)
        sixths_right.arrange(RIGHT, buff=0).shift(RIGHT * 3 + DOWN * 0.3)
        right_eq = MathTex(r"\frac{1}{3} = \frac{2}{6}", font_size=30, color=RED).next_to(sixths_right, DOWN, buff=0.3)

        self.play(Create(sixths_left), Write(left_eq), run_time=2.0)
        self.play(Create(sixths_right), Write(right_eq), run_time=2.0)
        self.wait(d[4] - 4.5)
        self.wait(0.5)

        # seg_05: "3/6 + 2/6 = 5/6"
        plus = MathTex("+", font_size=40).move_to(DOWN * 0.3)
        result = MathTex(r"\frac{3}{6} + \frac{2}{6} = \frac{5}{6}", font_size=38, color=GREEN).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(plus), Write(result), run_time=2.5)
        self.wait(d[5] - 2.5)
        self.wait(0.6)

        # seg_06: "Combined fills 5 out of 6."
        self.play(*[FadeOut(m) for m in self.mobjects if m != lcd_label], run_time=0.5)
        combined = VGroup()
        for i in range(6):
            r = Rectangle(width=0.7, height=2.5, color=WHITE, stroke_width=1,
                          fill_color=GREEN if i < 5 else GREY_E,
                          fill_opacity=0.5 if i < 5 else 0.1)
            combined.add(r)
        combined.arrange(RIGHT, buff=0)
        combined_label = MathTex(r"\frac{5}{6}", font_size=42, color=GREEN).next_to(combined, DOWN, buff=0.3)
        self.play(Create(combined), Write(combined_label), run_time=2.5)
        self.wait(d[6] - 3.0)

        # seg_07: takeaway
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        takeaway = Text("Find a common size, then count the pieces", font_size=30, color=BLUE)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.5)
        self.wait(d[7] - 3.1)
        self.play(FadeOut(takeaway), run_time=0.5)
