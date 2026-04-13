from manim import *


class RatioRootTestScene(Scene):
    D = [8.04, 8.19, 7.61, 8.59, 8.11, 7.63, 9.10, 7.51, 7.01, 7.34]

    def construct(self):
        d = self.D
        title = Text("Ratio and root tests", font_size=44, color=GOLD)
        self.play(Write(title), run_time=0.6)
        self.wait(d[0] - 0.6)

        self.play(title.animate.scale(0.45).to_edge(UP), run_time=0.5)
        ratio_def = MathTex(
            r"L = \lim_{n\to\infty} \left|\frac{a_{n+1}}{a_n}\right|",
            font_size=34,
        ).shift(UP * 0.8)
        self.play(Write(ratio_def), run_time=0.85)
        self.wait(d[1] - 0.5 - 0.85)

        self.play(ratio_def.animate.shift(UP * 0.9).scale(0.85), run_time=0.5)
        nl = NumberLine(
            x_range=[0, 2.2, 0.5],
            length=6.0,
            include_numbers=True,
            font_size=24,
        ).shift(DOWN * 0.6)
        dot1 = Dot(nl.n2p(0.45), color=GREEN)
        lab1 = MathTex(r"L<1", font_size=28, color=GREEN).next_to(dot1, UP, buff=0.15)
        self.play(Create(nl), FadeIn(dot1), Write(lab1), run_time=0.8)
        self.wait(d[2] - 0.5 - 0.8)

        self.play(FadeOut(lab1), run_time=0.5)
        dot2 = Dot(nl.n2p(1.35), color=RED)
        lab2 = MathTex(r"L>1", font_size=28, color=RED).next_to(dot2, UP, buff=0.15)
        self.play(FadeIn(dot2), Write(lab2), run_time=0.65)
        self.wait(d[3] - 0.5 - 0.65)

        self.play(FadeOut(lab2), run_time=0.5)
        dot3 = Dot(nl.n2p(1.0), color=YELLOW)
        lab3 = MathTex(r"L=1", font_size=28).next_to(dot3, DOWN, buff=0.2)
        self.play(FadeIn(dot3), Write(lab3), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.65)

        self.play(FadeOut(nl), FadeOut(dot1), FadeOut(dot2), FadeOut(dot3), FadeOut(lab3), run_time=0.5)
        self.play(FadeOut(ratio_def), run_time=0.5)
        root_def = MathTex(
            r"\rho = \lim_{n\to\infty} \sqrt[n]{\,|a_n|\,}",
            font_size=34,
        ).shift(UP * 0.3)
        self.play(Write(root_def), run_time=0.85)
        self.wait(d[5] - 0.5 - 0.5 - 0.85)

        self.play(root_def.animate.to_edge(UP).shift(DOWN * 0.35).scale(0.82), run_time=0.5)
        nl2 = NumberLine(x_range=[0, 2.0, 0.5], length=5.8, include_numbers=True, font_size=24).shift(DOWN * 0.5)
        self.play(Create(nl2), run_time=0.6)
        self.wait(d[6] - 0.5 - 0.6)

        self.play(FadeOut(nl2), run_time=0.5)
        exp = Text("Read exponential growth or decay of terms", font_size=28).to_edge(DOWN)
        self.play(FadeIn(exp), run_time=0.6)
        self.wait(d[7] - 0.5 - 0.6)

        self.play(FadeOut(exp), run_time=0.5)
        fac = Text("Factorials and powers simplify in ratios and roots", font_size=26, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(fac), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(fac), FadeOut(root_def), run_time=0.5)
        pick = MathTex(r"\text{Pick ratio or root: whichever limit is easier}", font_size=28).move_to(ORIGIN)
        self.play(Write(pick), run_time=0.75)
        self.wait(d[9] - 0.5 - 0.75)

        self.play(FadeOut(title), FadeOut(pick), run_time=0.5)
        self.wait(0.5)
