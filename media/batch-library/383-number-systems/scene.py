from manim import *


class FractionalExponentRootsScene(Scene):
    D = [4.03, 4.85, 4.03, 6.5, 4.78, 3.95, 6.28, 6.2, 4.55, 5.97]

    def construct(self):
        d = self.D
        h = Text("Fractional exponents ↔ roots", font_size=38, color=BLUE)
        self.play(Write(h), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(h.animate.scale(0.55).to_edge(UP), run_time=0.55)
        q = MathTex(r"x^{1/2}:\ (\text{?})^2 = x", font_size=36)
        self.play(Write(q), run_time=0.85)
        self.wait(d[1] - 0.55 - 0.85)

        self.play(FadeOut(q), run_time=0.45)
        s = MathTex(r"x^{1/2} = \sqrt{x}", font_size=48)
        self.play(Write(s), run_time=0.75)
        self.wait(d[2] - 0.45 - 0.75)

        self.play(s.animate.shift(UP * 0.8), run_time=0.5)
        ex = MathTex(r"9^{1/2} = 3,\quad 3^2 = 9", font_size=40).shift(DOWN * 0.2)
        self.play(Write(ex), run_time=0.95)
        self.wait(d[3] - 0.5 - 0.95)

        self.play(FadeOut(s), FadeOut(ex), run_time=0.5)
        q2 = MathTex(r"x^{1/3}:\ (\text{?})^3 = x", font_size=36)
        self.play(Write(q2), run_time=0.85)
        self.wait(d[4] - 0.5 - 0.85)

        self.play(FadeOut(q2), run_time=0.45)
        c = MathTex(r"x^{1/3} = \sqrt[3]{x}", font_size=48)
        self.play(Write(c), run_time=0.75)
        self.wait(d[5] - 0.45 - 0.75)

        self.play(c.animate.shift(UP * 0.8), run_time=0.5)
        ex2 = MathTex(r"8^{1/3} = 2,\quad 2^3 = 8", font_size=40).shift(DOWN * 0.2)
        self.play(Write(ex2), run_time=0.95)
        self.wait(d[6] - 0.5 - 0.95)

        self.play(FadeOut(c), FadeOut(ex2), run_time=0.5)
        rule = Text("Power on top, root index on bottom", font_size=30)
        self.play(Write(rule), run_time=0.85)
        self.wait(d[7] - 0.5 - 0.85)

        self.play(FadeOut(rule), run_time=0.45)
        nth = MathTex(r"x^{1/n} = \sqrt[n]{x}", font_size=46)
        self.play(Write(nth), run_time=0.75)
        self.wait(d[8] - 0.45 - 0.75)

        self.play(nth.animate.to_edge(UP).scale(0.85), run_time=0.55)
        fin = Text("Same rules as integer exponents", font_size=30).shift(DOWN * 0.2)
        self.play(FadeIn(fin), run_time=0.75)
        self.wait(d[9] - 0.55 - 0.75)

        self.play(FadeOut(h), FadeOut(nth), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
