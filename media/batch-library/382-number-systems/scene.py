from manim import *


class NegativeExponentShrinkScene(Scene):
    D = [6.35, 5.67, 4.7, 3.57, 5.0, 5.9, 6.05, 5.83, 5.53, 8.82]

    def construct(self):
        d = self.D
        t0 = Text("Negative exponents", font_size=40, color=YELLOW)
        t0b = Text("divide by the base", font_size=32).next_to(t0, DOWN)
        self.play(Write(t0), run_time=0.85)
        self.play(FadeIn(t0b), run_time=0.7)
        self.wait(d[0] - 0.85 - 0.7)

        self.play(FadeOut(t0), FadeOut(t0b), run_time=0.5)
        intro = Text("Powers of 3 — watch values shrink", font_size=32)
        self.play(Write(intro), run_time=0.75)
        self.wait(d[1] - 0.75 - 0.5)

        self.play(FadeOut(intro), run_time=0.5)
        m2 = MathTex(r"3^2 = 3 \times 3 = 9", font_size=44)
        self.play(Write(m2), run_time=0.85)
        self.wait(d[2] - 0.85 - 0.5)

        self.play(m2.animate.shift(UP * 1.2), run_time=0.55)
        m1 = MathTex(r"3^1 = 3", font_size=44).next_to(m2, DOWN, buff=0.5)
        self.play(Write(m1), run_time=0.65)
        self.wait(d[3] - 0.55 - 0.65)

        self.play(FadeOut(m1), run_time=0.45)
        m0 = MathTex(r"3^0 = 1", font_size=44).next_to(m2, DOWN, buff=0.5)
        self.play(Write(m0), run_time=0.7)
        self.wait(d[4] - 0.45 - 0.7)

        self.play(FadeOut(m0), run_time=0.45)
        mn1 = MathTex(r"3^{-1} = \frac{1}{3}", font_size=44).next_to(m2, DOWN, buff=0.45)
        self.play(Write(mn1), run_time=0.85)
        self.wait(d[5] - 0.45 - 0.85)

        self.play(FadeOut(mn1), run_time=0.45)
        mn2 = MathTex(r"3^{-2} = \frac{1}{9}", font_size=44).next_to(m2, DOWN, buff=0.45)
        self.play(Write(mn2), run_time=0.85)
        self.wait(d[6] - 0.45 - 0.85)

        self.play(FadeOut(m2), FadeOut(mn2), run_time=0.5)
        arr = Text("Exponent down by 1 → ÷ base", font_size=34, color=BLUE)
        self.play(Write(arr), run_time=0.85)
        self.wait(d[7] - 0.85 - 0.5)

        self.play(FadeOut(arr), run_time=0.5)
        gen = MathTex(r"a^{-n} = \frac{1}{a^n}", font_size=48)
        self.play(Write(gen), run_time=0.9)
        self.wait(d[8] - 0.9 - 0.5)

        self.play(gen.animate.scale(0.85).to_edge(UP), run_time=0.55)
        recap = Text("Repeated division shrinks the value (base > 1)", font_size=28).shift(DOWN * 0.3)
        self.play(FadeIn(recap), run_time=0.85)
        self.wait(d[9] - 0.55 - 0.85)

        self.play(FadeOut(gen), FadeOut(recap), run_time=0.5)
        self.wait(0.5)
