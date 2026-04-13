from manim import *


class SimplifyRadicalScene(Scene):
    D = [5.9, 3.35, 6.35, 5.98, 3.57, 5.75, 4.47, 5.38, 5.67, 5.97]

    def construct(self):
        d = self.D
        t = Text("Simplify radicals", font_size=42, color=YELLOW)
        t2 = Text("pull out perfect squares", font_size=30).next_to(t, DOWN)
        self.play(Write(t), run_time=0.65)
        self.play(FadeIn(t2), run_time=0.6)
        self.wait(d[0] - 0.65 - 0.6)

        self.play(FadeOut(t), FadeOut(t2), run_time=0.45)
        start = MathTex(r"\sqrt{50}", font_size=56)
        self.play(Write(start), run_time=0.75)
        self.wait(d[1] - 0.45 - 0.75)

        self.play(start.animate.shift(UP * 1.0), run_time=0.5)
        fac = MathTex(r"50 = 25 \times 2", font_size=44).shift(DOWN * 0.1)
        self.play(Write(fac), run_time=0.9)
        self.wait(d[2] - 0.5 - 0.9)

        self.play(FadeOut(fac), run_time=0.45)
        spl = MathTex(r"\sqrt{50} = \sqrt{25}\cdot\sqrt{2}", font_size=40)
        self.play(Write(spl), run_time=0.95)
        self.wait(d[3] - 0.45 - 0.95)

        self.play(Indicate(spl, color=GREEN, scale_factor=1.05), run_time=0.65)
        self.wait(d[4] - 0.45 - 0.65)

        self.play(FadeOut(spl), run_time=0.45)
        res = MathTex(r"\sqrt{50} = 5\sqrt{2}", font_size=50)
        self.play(Write(res), run_time=0.85)
        self.wait(d[5] - 0.45 - 0.85)

        self.play(res.animate.shift(UP * 0.6), run_time=0.5)
        note = Text("Pulled out 25 = 5²", font_size=30, color=GREEN).shift(DOWN * 0.5)
        self.play(FadeIn(note), run_time=0.65)
        self.wait(d[6] - 0.5 - 0.65)

        self.play(FadeOut(note), run_time=0.45)
        left = Text("2 has no perfect square factor > 1", font_size=28).shift(DOWN * 0.5)
        self.play(Write(left), run_time=0.8)
        self.wait(d[7] - 0.45 - 0.8)

        self.play(FadeOut(left), run_time=0.45)
        std = Text("Smallest possible radicand", font_size=32, color=BLUE)
        self.play(Write(std), run_time=0.75)
        self.wait(d[8] - 0.45 - 0.75)

        self.play(FadeOut(start), FadeOut(res), FadeOut(std), run_time=0.5)
        big = Text("Repeat: factor, split, simplify roots of squares", font_size=28)
        self.play(Write(big), run_time=0.85)
        self.wait(d[9] - 0.5 - 0.85)

        self.play(FadeOut(big), run_time=0.5)
        self.wait(0.5)
