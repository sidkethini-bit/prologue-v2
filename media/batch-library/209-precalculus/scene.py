from manim import *


class PolynomialEndBehavior209Scene(Scene):
    D = [8.50, 9.53, 9.05, 8.21, 8.57, 8.55, 8.40, 8.86, 8.16, 8.28]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[-2.4, 2.4, 1],
            y_range=[-2.4, 2.4, 1],
            x_length=5.2,
            y_length=4.0,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.45)

        def g(fn, tr, col=BLUE):
            return ParametricFunction(
                lambda t, f=fn: axes.c2p(t, f(t)),
                t_range=tr,
                color=col,
                stroke_width=3,
            )

        title = Text("Polynomials: degree 1–5", font_size=36, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.62).to_edge(UP), run_time=0.65)
        self.play(Create(axes), run_time=0.65)
        lin = g(lambda x: 0.85 * x, [-2.2, 2.2], GREEN)
        a1 = Arrow(axes.c2p(1.6, 0.85 * 1.6), axes.c2p(2.2, 0.85 * 2.2), buff=0, color=GREEN)
        a2 = Arrow(axes.c2p(-1.6, -0.85 * 1.6), axes.c2p(-2.2, -0.85 * 2.2), buff=0, color=GREEN)
        self.play(Create(lin), run_time=0.65)
        self.play(GrowFromCenter(a1), GrowFromCenter(a2), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65 - 0.65 - 0.65)

        self.play(FadeOut(a1), FadeOut(a2), FadeOut(lin), run_time=0.5)
        quad = g(lambda x: 0.45 * x * x - 1.1, [-2.1, 2.1], YELLOW)
        vx = axes.c2p(0, -1.1)
        vtx = Dot(vx, color=RED)
        self.play(Create(quad), run_time=0.65)
        self.play(FadeIn(vtx), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(quad), FadeOut(vtx), run_time=0.5)
        cub = g(lambda x: 0.18 * x * x * x, [-2.2, 2.2], ORANGE)
        self.play(Create(cub), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.5)

        self.play(FadeOut(cub), run_time=0.5)
        qua = g(lambda x: 0.12 * x ** 4 - 1.0, [-2.0, 2.0], PURPLE)
        self.play(Create(qua), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.5)

        self.play(FadeOut(qua), run_time=0.5)
        qui = g(lambda x: 0.08 * x ** 5, [-2.0, 2.0], MAROON)
        self.play(Create(qui), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.5)

        self.play(FadeOut(qui), run_time=0.5)
        lead = MathTex(r"+x^n:\ \text{right end } \uparrow\ (\text{odd, } a>0)", font_size=30).shift(UP * 0.35)
        self.play(Write(lead), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(lead), run_time=0.5)
        eo = Text("Even degree: same ends · Odd degree: opposite ends", font_size=26).shift(UP * 0.3)
        self.play(FadeIn(eo), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(eo), run_time=0.5)
        tp = MathTex(r"\text{turning points} \le n-1", font_size=34).shift(UP * 0.35)
        self.play(Write(tp), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(tp), run_time=0.5)
        fin = Text("Match ends + count peaks and valleys to sanity-check", font_size=26).shift(UP * 0.25)
        self.play(FadeIn(fin), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(FadeOut(fin), FadeOut(axes), FadeOut(title), run_time=0.5)
        self.wait(0.5)
