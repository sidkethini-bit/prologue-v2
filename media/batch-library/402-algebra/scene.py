from manim import *


class DifferenceOfSquaresAreaScene(Scene):
    D = [7.25, 4.802, 6.05, 7.106, 5.69, 6.29, 6.914, 6.818, 6.458, 7.202]

    def construct(self):
        d = self.D

        f = MathTex(r"a^2 - b^2 = (a+b)(a-b)", font_size=40, color=YELLOW).to_edge(UP)
        self.play(Write(f), run_time=0.8)
        self.wait(d[0] - 0.8)

        self.play(f.animate.scale(0.75).to_edge(UP), run_time=0.55)
        a, b = 2.6, 1.0
        o = LEFT * 2.0 + DOWN * 0.35

        def P(x, y):
            return o + RIGHT * x + UP * y

        big = Polygon(
            P(0, 0),
            P(a, 0),
            P(a, a),
            P(0, a),
            color=BLUE,
            fill_opacity=0.22,
            stroke_width=3,
        )
        self.play(Create(big), run_time=0.75)
        self.wait(d[1] - 0.55 - 0.75)

        small = Polygon(
            P(a - b, a - b),
            P(a, a - b),
            P(a, a),
            P(a - b, a),
            color=RED,
            fill_opacity=0.4,
            stroke_width=2,
        )
        self.play(FadeIn(small), run_time=0.65)
        self.wait(d[2] - 0.65)

        l_shape = Polygon(
            P(0, 0),
            P(a, 0),
            P(a, a - b),
            P(a - b, a - b),
            P(a - b, a),
            P(0, a),
            color=GREEN,
            fill_opacity=0.38,
            stroke_width=2,
        )
        self.play(FadeOut(small), FadeOut(big), FadeIn(l_shape), run_time=0.85)
        self.wait(d[3] - 0.85)

        cut = DashedLine(P(a - b, a - b), P(a, a), color=WHITE)
        self.play(Create(cut), run_time=0.55)
        self.wait(d[4] - 0.55)

        strip1 = Polygon(
            P(0, a - b),
            P(a - b, a - b),
            P(a - b, a),
            P(0, a),
            color=TEAL,
            fill_opacity=0.42,
            stroke_width=2,
        )
        strip2 = Polygon(
            P(0, 0),
            P(a, 0),
            P(a, a - b),
            P(0, a - b),
            color=MAROON,
            fill_opacity=0.42,
            stroke_width=2,
        )
        self.play(FadeOut(l_shape), FadeIn(strip1), FadeIn(strip2), run_time=0.9)
        self.wait(d[5] - 0.9)

        merged = Rectangle(width=a + b, height=a - b, color=GOLD, fill_opacity=0.35, stroke_width=3).move_to(DOWN * 0.2)
        lbl_w = MathTex(r"a+b", font_size=28).next_to(merged, DOWN, buff=0.12)
        lbl_h = MathTex(r"a-b", font_size=28).next_to(merged, LEFT, buff=0.12)
        self.play(
            FadeOut(strip1),
            FadeOut(strip2),
            FadeOut(cut),
            FadeIn(merged),
            FadeIn(lbl_w),
            FadeIn(lbl_h),
            run_time=0.95,
        )
        self.wait(d[6] - 0.95)

        self.play(Indicate(merged, color=WHITE, scale_factor=1.05), run_time=0.65)
        self.wait(d[7] - 0.65)

        alg = MathTex(r"(a+b)(a-b) = a^2 - b^2", font_size=32, color=WHITE).shift(UP * 0.55)
        self.play(Write(alg), run_time=0.85)
        self.wait(d[8] - 0.85)

        self.play(FadeOut(alg), run_time=0.45)
        spd = Text("Geometry matches the factoring shortcut", font_size=26, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(spd), run_time=0.6)
        self.wait(d[9] - 0.45 - 0.6 - 0.55 - 0.5)

        self.play(
            FadeOut(spd),
            FadeOut(merged),
            FadeOut(lbl_w),
            FadeOut(lbl_h),
            FadeOut(f),
            run_time=0.55,
        )
        self.wait(0.5)
