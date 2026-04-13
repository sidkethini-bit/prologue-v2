from manim import *

class LaplaceODEScene(Scene):
    D = [9.84, 9.43, 10.80, 9.34, 9.24, 8.04, 8.52, 9.12, 7.18, 8.76]
    def construct(self):
        d = self.D
        title = Text("Laplace transform route", font_size=38, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        self.wait(d[0] - 0.55)

        tdom = MathTex(r"y'' + a y' + b y = g(t)", font_size=30).shift(LEFT * 3.3 + UP * 0.3)
        sdom = MathTex(r"Y(s) = \cdots", font_size=32).shift(RIGHT * 3.0 + UP * 0.3)
        arr = Arrow(LEFT * 0.9 + UP * 0.3, RIGHT * 0.9 + UP * 0.3, buff=0.1, color=YELLOW)

        self.play(Write(tdom), run_time=0.6)
        self.wait(d[1] - 0.6)

        self.play(GrowFromCenter(arr), FadeIn(sdom), run_time=0.65)
        self.wait(d[2] - 0.65)

        rule = MathTex(r"\mathcal{L}\{y'\} = sY - y(0)", font_size=28).shift(DOWN * 1.35)
        self.play(Write(rule), run_time=0.55)
        self.wait(d[3] - 0.55)

        self.play(FadeOut(rule), run_time=0.5)
        alg = MathTex(r"\text{Algebra in } s \text{, then } \mathcal{L}^{-1}", font_size=28).shift(DOWN * 1.35)
        self.play(Write(alg), run_time=0.55)
        self.wait(d[4] - 0.55)

        self.play(FadeOut(alg), run_time=0.5)
        ic = Text("Initial conditions enter automatically", font_size=26).to_edge(DOWN)
        self.play(FadeIn(ic), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(ic), run_time=0.5)
        st = Text("Steps and impulses become rational shifts", font_size=24).shift(DOWN * 2.25)
        self.play(FadeIn(st), run_time=0.55)
        self.wait(d[6] - 0.55)

        self.play(FadeOut(st), run_time=0.5)
        pole = MathTex(r"\text{Poles of } Y \Rightarrow \text{modes of } y(t)", font_size=26).shift(UP * 2.05)
        self.play(Write(pole), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(pole), run_time=0.5)
        self.play(Indicate(sdom, scale_factor=1.05), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(FadeOut(title), FadeOut(tdom), FadeOut(sdom), FadeOut(arr), run_time=0.55)
        fin = Text("ODE in t becomes algebra in s, then invert", font_size=28).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
