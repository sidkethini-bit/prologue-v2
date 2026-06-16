from manim import *


class ExponentRulesScene(Scene):
    D = [9.21, 11.56, 9.07, 9.4, 11.9, 7.77, 9.81, 12.33, 8.35, 8.95]

    def construct(self):
        d = self.D
        t = Text("Exponent rules (same base)", font_size=40, color=BLUE)
        self.play(Write(t), run_time=1.5)
        self.wait(d[0] - 1.5)

        self.play(FadeOut(t), run_time=0.5)
        p1 = MathTex(r"a^2 \cdot a^3", font_size=52)
        self.play(Write(p1), run_time=1.25)
        self.wait(d[1] - 1.75)

        expanded = MathTex(r"a\cdot a \;\cdot\; a\cdot a\cdot a", font_size=40)
        expanded.next_to(p1, DOWN, buff=0.55)
        self.play(FadeIn(expanded), run_time=1.25)
        self.wait(d[2] - 1.75)

        res1 = MathTex(r"= a^5", font_size=52).next_to(p1, RIGHT, buff=0.5)
        self.play(Write(res1), run_time=1.0)
        self.wait(d[3] - 1.5)

        self.play(FadeOut(p1), FadeOut(expanded), FadeOut(res1), run_time=0.5)
        p2 = MathTex(r"(a^2)^3", font_size=52)
        self.play(Write(p2), run_time=1.0)
        self.wait(d[4] - 1.5)

        step = MathTex(r"= a^2 \cdot a^2 \cdot a^2", font_size=36).next_to(p2, DOWN, buff=0.45)
        self.play(Write(step), run_time=1.25)
        self.wait(d[5] - 1.75)

        self.play(FadeOut(step), run_time=0.5)
        res2 = MathTex(r"= a^6", font_size=52).next_to(p2, RIGHT, buff=0.45)
        self.play(Write(res2), run_time=1.0)
        self.wait(d[6] - 1.5)

        self.play(FadeOut(p2), FadeOut(res2), run_time=0.5)
        p3 = MathTex(r"\frac{a^5}{a^2}", font_size=52)
        self.play(Write(p3), run_time=1.0)
        self.wait(d[7] - 1.5)

        cancel = MathTex(r"= a^{5-2} = a^3", font_size=44).next_to(p3, DOWN, buff=0.45)
        self.play(Write(cancel), run_time=1.25)
        self.wait(d[8] - 1.75)

        self.play(FadeOut(p3), FadeOut(cancel), run_time=0.5)
        warn = Text("Same base in every factor", font_size=36, color=YELLOW)
        self.play(FadeIn(warn), run_time=0.75)
        self.wait(d[9] - 1.25)

        self.play(FadeOut(warn), run_time=0.5)
        self.wait(0.5)
