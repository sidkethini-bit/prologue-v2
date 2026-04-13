from manim import *


class DecimalPlaceValueScene(Scene):
    D = [5.67, 5.45, 5.08, 6.28, 6.35, 5.15, 6.8, 6.42, 5.38, 6.73]

    def construct(self):
        d = self.D
        t = Text("Decimal place value", font_size=44, color=BLUE)
        self.play(Write(t), run_time=1.5)
        self.wait(d[0] - 1.5)

        self.play(FadeOut(t), run_time=0.5)
        num = MathTex(r"3.47", font_size=72)
        self.play(Write(num), run_time=1.25)
        self.wait(d[1] - 1.75)

        col1 = Text("Ones", font_size=28, color=YELLOW)
        d3 = MathTex(r"3", font_size=64).next_to(col1, DOWN)
        c1 = VGroup(col1, d3)
        self.play(FadeIn(c1.shift(LEFT * 2.2)), run_time=0.75)
        self.wait(d[2] - 1.25)

        col2 = Text("Tenths", font_size=28, color=GREEN)
        d4 = MathTex(r"4", font_size=64).next_to(col2, DOWN)
        c2 = VGroup(col2, d4).next_to(c1, RIGHT, buff=1.2)
        self.play(FadeIn(c2), run_time=0.75)
        self.wait(d[3] - 1.25)

        col3 = Text("Hundredths", font_size=26, color=TEAL)
        d7 = MathTex(r"7", font_size=64).next_to(col3, DOWN)
        c3 = VGroup(col3, d7).next_to(c2, RIGHT, buff=1.0)
        self.play(FadeIn(c3), run_time=0.75)
        self.wait(d[4] - 1.25)

        self.play(
            FadeOut(num),
            c1.animate.shift(UP * 0.3),
            c2.animate.shift(UP * 0.3),
            c3.animate.shift(UP * 0.3),
            run_time=0.75,
        )
        self.wait(d[5] - 1.25)

        brace = Brace(VGroup(c1, c2, c3), UP, color=GRAY)
        self.play(Create(brace), run_time=0.75)
        self.wait(d[6] - 1.25)

        self.play(FadeOut(brace), run_time=0.5)
        exp = MathTex(r"3 + 0.4 + 0.07", font_size=44).to_edge(DOWN, buff=0.8)
        self.play(Write(exp), run_time=1.25)
        self.wait(d[7] - 1.75)

        exp2 = MathTex(r"= 3.47", font_size=44).next_to(exp, DOWN, buff=0.35)
        self.play(Write(exp2), run_time=1.0)
        self.wait(d[8] - 1.5)

        box = SurroundingRectangle(VGroup(c1, c2, c3, exp, exp2), color=BLUE, buff=0.2)
        self.play(Create(box), run_time=0.75)
        self.wait(d[9] - 1.25)

        self.play(FadeOut(box), FadeOut(exp), FadeOut(exp2), FadeOut(c1), FadeOut(c2), FadeOut(c3), run_time=0.5)
        self.wait(0.5)
