from manim import *


class GramSchmidt133Scene(Scene):
    D = [6.48, 5.33, 7.56, 6.12, 6.67, 6.31, 6.60, 6.55, 7.25, 6.55]

    def construct(self):
        d = self.D
        u = 0.0
        title = Text("Gram-Schmidt: orthogonalize then normalize", font_size=32, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        axes = Axes(x_range=[-0.5, 3.5, 1], y_range=[-0.5, 3.5, 1], x_length=6.5, y_length=5).shift(DOWN * 0.25)
        self.play(Create(axes), run_time=0.6)
        u += 0.6
        o = axes.c2p(0, 0)
        v1 = Arrow(o, axes.c2p(2.2, 0.5), color=BLUE, buff=0, stroke_width=4)
        v2 = Arrow(o, axes.c2p(1.4, 2.0), color=RED, buff=0, stroke_width=4)
        self.play(Create(v1), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        e1 = Arrow(o, axes.c2p(2.0, 0.45), color=YELLOW, buff=0, stroke_width=4)
        self.play(Transform(v1, e1), run_time=0.65)
        u += 0.65
        l1 = MathTex(r"\mathbf{e}_1", font_size=30, color=YELLOW).next_to(v1.get_end(), DOWN, buff=0.1)
        self.play(Write(l1), run_time=0.5)
        u += 0.5
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        self.play(Create(v2), run_time=0.55)
        u += 0.55
        proj = DashedLine(axes.c2p(1.1, 0.25), axes.c2p(1.4, 2.0), color=GREY_A)
        self.play(Create(proj), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        u_vec = Arrow(o, axes.c2p(0.35, 1.75), color=GREEN, buff=0, stroke_width=4)
        self.play(Transform(v2, u_vec), FadeOut(proj), run_time=0.7)
        u += 0.7
        l2 = MathTex(r"\mathbf{e}_2", font_size=30, color=GREEN).next_to(v2.get_end(), LEFT, buff=0.1)
        self.play(Write(l2), run_time=0.5)
        u += 0.5
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        st = Text("Subtract projections onto previous vectors, then normalize each new piece", font_size=22).shift(DOWN * 2.55)
        self.play(FadeIn(st), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        self.play(FadeOut(st), run_time=0.5)
        u += 0.5
        ot = MathTex(r"\mathbf{e}_i\cdot \mathbf{e}_j=0\ (i\neq j)", font_size=28).shift(DOWN * 2.55)
        self.play(Write(ot), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(ot), run_time=0.5)
        u += 0.5
        nm = MathTex(r"\|\mathbf{e}_i\|=1", font_size=32).shift(DOWN * 2.55)
        self.play(FadeIn(nm), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(nm), run_time=0.5)
        u += 0.5
        nu = Text("Stable variants tweak order and rescaling for floating point", font_size=22).shift(DOWN * 2.55)
        self.play(Write(nu), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(nu), run_time=0.5)
        u += 0.5
        fin = Text("Repeat subtract-project-normalize for each new independent direction", font_size=22).shift(DOWN * 2.55)
        self.play(FadeIn(fin), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(FadeOut(fin), FadeOut(l1), FadeOut(l2), FadeOut(v1), FadeOut(v2), FadeOut(axes), FadeOut(title), run_time=0.55)
        self.wait(0.5)
