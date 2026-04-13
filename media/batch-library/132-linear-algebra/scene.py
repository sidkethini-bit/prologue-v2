from manim import *


class Proj132Scene(Scene):
    D = [6.43, 6.94, 6.41, 7.20, 7.80, 7.01, 6.39, 6.55, 7.15, 7.27]

    def construct(self):
        d = self.D
        u = 0.0
        title = Text("Projection and orthogonal complement", font_size=34, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        axes = Axes(x_range=[-0.5, 3.5, 1], y_range=[-0.5, 2.5, 1], x_length=7, y_length=4.2).shift(DOWN * 0.35)
        self.play(Create(axes), run_time=0.6)
        u += 0.6
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        o = axes.c2p(0, 0)
        uu = Arrow(o, axes.c2p(2.4, 0.6), color=BLUE, buff=0, stroke_width=4)
        vv = Arrow(o, axes.c2p(2.0, 1.8), color=RED, buff=0, stroke_width=4)
        lu = MathTex(r"\mathbf{u}", font_size=32, color=BLUE).next_to(uu.get_end(), UP, buff=0.1)
        lv = MathTex(r"\mathbf{v}", font_size=32, color=RED).next_to(vv.get_end(), LEFT, buff=0.1)
        self.play(Create(uu), Write(lu), run_time=0.55)
        u += 0.55
        self.play(Create(vv), Write(lv), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        proj_tip = axes.c2p(1.6, 0.4)
        pr = Arrow(o, proj_tip, color=GREEN, buff=0, stroke_width=4)
        dp = DashedLine(vv.get_end(), proj_tip, color=ORANGE, stroke_width=2)
        self.play(Create(pr), run_time=0.55)
        u += 0.55
        self.play(Create(dp), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        tri = Text("v equals projection plus perpendicular residual", font_size=24).shift(DOWN * 2.45)
        self.play(Write(tri), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        self.play(FadeOut(tri), run_time=0.5)
        u += 0.5
        dot = MathTex(r"\mathrm{proj}_{\mathbf{u}}\mathbf{v}\parallel \mathbf{u}", font_size=28).shift(DOWN * 2.45)
        self.play(FadeIn(dot), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        self.play(FadeOut(dot), run_time=0.5)
        u += 0.5
        un = MathTex(r"\hat{\mathbf{u}}=\mathbf{u}/\|\mathbf{u}\|", font_size=28).shift(DOWN * 2.45)
        self.play(Write(un), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(un), run_time=0.5)
        u += 0.5
        res = Text("Orthogonal residual feeds least squares and orthogonalization", font_size=22).shift(DOWN * 2.45)
        self.play(FadeIn(res), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(res), run_time=0.5)
        u += 0.5
        sp = Text("Projection plus complement decomposes the vector cleanly", font_size=24).shift(DOWN * 2.45)
        self.play(Write(sp), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(sp), run_time=0.5)
        u += 0.5
        hi = Text("Higher dimensions generalize the same along versus across split", font_size=22).shift(DOWN * 2.45)
        self.play(FadeIn(hi), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(
            FadeOut(hi),
            FadeOut(dp),
            FadeOut(pr),
            FadeOut(vv),
            FadeOut(uu),
            FadeOut(lu),
            FadeOut(lv),
            FadeOut(axes),
            FadeOut(title),
            run_time=0.55,
        )
        self.wait(0.5)
