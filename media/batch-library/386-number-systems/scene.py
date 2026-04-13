from manim import *


class RepeatingTerminatingDecimalsScene(Scene):
    D = [4.92, 5.23, 5.45, 5.83, 4.55, 6.05, 6.12, 3.88, 8.07, 6.27]

    def construct(self):
        d = self.D
        h = Text("Long division → decimal type", font_size=38, color=BLUE)
        self.play(Write(h), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(h.animate.scale(0.55).to_edge(UP), run_time=0.55)
        a = MathTex(r"1 \div 8", font_size=50)
        self.play(Write(a), run_time=0.75)
        self.wait(d[1] - 0.55 - 0.75)

        self.play(a.animate.shift(LEFT * 2.2), run_time=0.5)
        s1 = Text("10 ÷ 8 → 1, rem 2", font_size=30).shift(RIGHT * 1.2)
        self.play(FadeIn(s1), run_time=0.65)
        self.wait(d[2] - 0.5 - 0.65)

        self.play(FadeOut(s1), run_time=0.45)
        s2 = Text("20 ÷ 8 → 2, rem 4", font_size=30).shift(RIGHT * 1.2)
        self.play(FadeIn(s2), run_time=0.65)
        self.wait(d[3] - 0.45 - 0.65)

        self.play(FadeOut(s2), run_time=0.45)
        s3 = Text("40 ÷ 8 → 5, rem 0", font_size=30, color=GREEN).shift(RIGHT * 1.2)
        self.play(FadeIn(s3), run_time=0.65)
        self.wait(d[4] - 0.45 - 0.65)

        self.play(FadeOut(a), FadeOut(s3), run_time=0.5)
        t8 = MathTex(r"\frac{1}{8} = 0.125", font_size=48)
        self.play(Write(t8), run_time=0.85)
        self.wait(d[5] - 0.5 - 0.85)

        self.play(FadeOut(t8), run_time=0.45)
        b = MathTex(r"1 \div 3", font_size=50)
        self.play(Write(b), run_time=0.75)
        self.wait(d[6] - 0.45 - 0.75)

        self.play(b.animate.shift(UP * 0.5), run_time=0.5)
        rep = MathTex(r"0.333\ldots", font_size=48).shift(DOWN * 0.5)
        self.play(Write(rep), run_time=0.85)
        self.wait(d[7] - 0.5 - 0.85)

        self.play(FadeOut(b), FadeOut(rep), run_time=0.5)
        term = Text("Terminates: denominator 2ᵃ5ᵇ only", font_size=28, color=GREEN)
        self.play(Write(term), run_time=0.9)
        self.wait(d[8] - 0.5 - 0.9)

        self.play(FadeOut(term), run_time=0.45)
        rep2 = Text("Repeats: other primes in denominator", font_size=28, color=YELLOW)
        self.play(Write(rep2), run_time=0.85)
        self.wait(d[9] - 0.45 - 0.85)

        self.play(FadeOut(h), FadeOut(rep2), run_time=0.5)
        self.wait(0.5)
