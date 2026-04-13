from manim import *


class DotProd139Scene(Scene):
    D = [5.62, 6.65, 7.08, 6.63, 6.53, 7.20, 6.51, 7.03, 6.31, 6.60]

    def construct(self):
        d = self.D
        u = 0.0
        title = Text("Dot product: projection length times magnitude", font_size=30, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        axes = Axes(x_range=[-0.5, 3.5, 1], y_range=[-0.5, 2.5, 1], x_length=7, y_length=4.2).shift(DOWN * 0.35)
        self.play(Create(axes), run_time=0.6)
        u += 0.6
        o = axes.c2p(0, 0)
        w = Arrow(o, axes.c2p(2.6, 0.5), color=BLUE, buff=0, stroke_width=4)
        v = Arrow(o, axes.c2p(1.5, 1.6), color=RED, buff=0, stroke_width=4)
        self.play(Create(w), run_time=0.55)
        u += 0.55
        self.play(Create(v), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        proj_tip = axes.c2p(1.4, 0.27)
        pr = DashedLine(o, proj_tip, color=GREEN, stroke_width=3)
        drop = DashedLine(v.get_end(), proj_tip, color=GREY_A, stroke_width=2)
        self.play(Create(pr), run_time=0.55)
        u += 0.55
        self.play(Create(drop), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        f = MathTex(r"\mathbf{v}\cdot\mathbf{w}=\|\mathbf{w}\|\cdot(\text{proj length})", font_size=26).shift(DOWN * 2.45)
        self.play(Write(f), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        self.play(FadeOut(f), run_time=0.5)
        u += 0.5
        ort = MathTex(r"\mathbf{v}\cdot\mathbf{w}=0 \text{ when orthogonal}", font_size=28).shift(DOWN * 2.45)
        self.play(FadeIn(ort), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        self.play(FadeOut(ort), run_time=0.5)
        u += 0.5
        par = Text("Parallel inputs make the shadow as long as possible", font_size=24).shift(DOWN * 2.45)
        self.play(Write(par), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        self.play(FadeOut(par), run_time=0.5)
        u += 0.5
        cos = MathTex(r"\mathbf{v}\cdot\mathbf{w}=\|\mathbf{v}\|\|\mathbf{w}\|\cos\theta", font_size=30).shift(DOWN * 2.45)
        self.play(FadeIn(cos), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(cos), run_time=0.5)
        u += 0.5
        alg = Text("Same number as multiply matching components and add", font_size=24).shift(DOWN * 2.45)
        self.play(Write(alg), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(alg), run_time=0.5)
        u += 0.5
        un = MathTex(r"\mathbf{v}\cdot \hat{\mathbf{e}}_i=v_i", font_size=32).shift(DOWN * 2.45)
        self.play(FadeIn(un), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(un), run_time=0.5)
        u += 0.5
        mem = Text("Remember: shadow along one times length of the other", font_size=24).shift(DOWN * 2.45)
        self.play(Write(mem), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(FadeOut(mem), FadeOut(drop), FadeOut(pr), FadeOut(v), FadeOut(w), FadeOut(axes), FadeOut(title), run_time=0.55)
        self.wait(0.5)
