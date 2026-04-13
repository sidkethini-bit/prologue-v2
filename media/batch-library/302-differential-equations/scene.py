from manim import *

class IntegratingFactorScene(Scene):
    D = [10.39, 8.91, 9.05, 9.15, 9.46, 9.07, 7.87, 7.66, 7.54, 7.73]
    def construct(self):
        d = self.D
        title = Text("Integrating factor", font_size=40, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        self.wait(d[0] - 0.55)

        std = MathTex(r"y' + P(x) y = Q(x)", font_size=34).shift(UP * 0.9)
        self.play(Write(std), run_time=0.55)
        self.wait(d[1] - 0.55)

        mu = MathTex(r"\mu(x) = e^{\int P(x)\,dx}", font_size=34).shift(UP * 0.9)
        self.play(Transform(std, mu), run_time=0.65)
        self.wait(d[2] - 0.65)

        prod = MathTex(r"(\mu y)' = \mu Q(x)", font_size=32).shift(UP * 0.2)
        self.play(Write(prod), run_time=0.55)
        self.wait(d[3] - 0.55)

        self.play(FadeOut(prod), run_time=0.5)
        integ = MathTex(r"\mu y = \int \mu Q\,dx + C", font_size=32).shift(UP * 0.2)
        self.play(Write(integ), run_time=0.55)
        self.wait(d[4] - 0.55)

        self.play(FadeOut(integ), run_time=0.5)
        finy = MathTex(r"y = \frac{1}{\mu}\Big(\int \mu Q\,dx + C\Big)", font_size=28).shift(UP * 0.15)
        self.play(Write(finy), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(finy), run_time=0.5)
        nz = Text("μ is never zero; no spurious roots from multiplication", font_size=24).to_edge(DOWN)
        self.play(FadeIn(nz), run_time=0.55)
        self.wait(d[6] - 0.55)

        self.play(FadeOut(nz), run_time=0.5)
        cmp_ = Text("Organized cousin of separation for linear first order", font_size=24).shift(DOWN * 2.25)
        self.play(FadeIn(cmp_), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(cmp_), run_time=0.5)
        self.play(Indicate(std, scale_factor=1.05), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(FadeOut(title), FadeOut(std), run_time=0.55)
        fin = Text("Multiply, recognize product rule, integrate once", font_size=28).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
