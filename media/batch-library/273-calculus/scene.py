from manim import *


class PartialFractions273Scene(Scene):
    D = [7.49, 5.52, 7.47, 6.46, 7.27, 6.84, 6.70, 6.91, 6.96, 7.61]

    def construct(self):
        d = self.D

        title = Text("Integration by partial fractions", font_size=36, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(title.animate.scale(0.78).to_edge(UP), run_time=0.55)
        fac = MathTex(r"Q(x)\ \text{factored completely}", font_size=34).shift(UP * 0.85)
        self.play(Write(fac), run_time=0.65)
        self.wait(d[1] - 0.55 - 0.65)

        self.play(FadeOut(fac), run_time=0.5)
        lin = MathTex(r"\frac{A}{x-r}+\frac{B}{x-s}+\cdots", font_size=32).shift(UP * 0.55)
        self.play(Write(lin), run_time=0.65)
        self.wait(d[2] - 0.5 - 0.65)

        self.play(FadeOut(lin), run_time=0.5)
        rep = MathTex(r"\frac{A_1}{x-r}+\frac{A_2}{(x-r)^2}+\cdots", font_size=28).shift(UP * 0.55)
        self.play(Write(rep), run_time=0.65)
        self.wait(d[3] - 0.5 - 0.65)

        self.play(FadeOut(rep), run_time=0.5)
        quad = MathTex(r"\frac{Mx+N}{x^2+px+q}\quad(\text{irreducible})", font_size=28).shift(UP * 0.55)
        self.play(Write(quad), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.65)

        self.play(FadeOut(quad), run_time=0.5)
        solve = Text("Clear denominators or cover-up to find A, B, and similar constants", font_size=24).shift(UP * 0.45)
        self.play(FadeIn(solve), run_time=0.65)
        self.wait(d[5] - 0.5 - 0.65)

        self.play(FadeOut(solve), run_time=0.5)
        easy = MathTex(r"\int\frac{A}{x-r}\,dx,\quad \int\frac{Mx+N}{x^2+px+q}\,dx", font_size=26).shift(UP * 0.35)
        self.play(Write(easy), run_time=0.65)
        self.wait(d[6] - 0.5 - 0.65)

        self.play(FadeOut(easy), run_time=0.5)
        bridge = Text("One rational integrand becomes a short sum of simpler pieces", font_size=24).shift(UP * 0.45)
        self.play(Write(bridge), run_time=0.65)
        self.wait(d[7] - 0.5 - 0.65)

        self.play(FadeOut(bridge), run_time=0.5)
        longdiv = Text("If degree of P is not less than Q, divide first with polynomial long division", font_size=22).shift(UP * 0.45)
        self.play(FadeIn(longdiv), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(longdiv), run_time=0.5)
        fin = Text("Partial fractions are the algebra bridge to elementary antiderivatives", font_size=24).shift(UP * 0.45)
        self.play(Write(fin), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(FadeOut(fin), FadeOut(title), run_time=0.65)
        self.wait(0.5)
