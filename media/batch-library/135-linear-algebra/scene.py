from manim import *


class NullSpace135Scene(Scene):
    D = [6.00, 6.51, 6.22, 6.19, 6.48, 6.51, 6.31, 5.69, 6.53, 6.53]

    def construct(self):
        d = self.D
        u = 0.0
        title = Text("Null space: vectors that map to zero", font_size=34, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        eq = MathTex(r"A\mathbf{x}=\mathbf{0}", font_size=38).shift(UP * 1.55)
        self.play(Write(eq), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        plane = NumberPlane(x_range=[-3, 3], y_range=[-2, 2], faded_line_ratio=0.4).scale(0.55).shift(DOWN * 0.35)
        self.play(Create(plane), run_time=0.6)
        u += 0.6
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        A = MathTex(r"A=\begin{bmatrix}1&2\\2&4\end{bmatrix}", font_size=32).to_corner(UR).shift(LEFT * 0.2 + DOWN * 0.4)
        self.play(Write(A), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        line = Line(plane.c2p(-2.5, 1.25), plane.c2p(2.5, -1.25), color=YELLOW, stroke_width=4)
        self.play(Create(line), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        t1 = Text("Whole lines can collapse to the origin under a dependent map", font_size=24).shift(DOWN * 2.45)
        self.play(FadeIn(t1), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        self.play(FadeOut(t1), run_time=0.5)
        u += 0.5
        t2 = MathTex(r"\mathbf{x}_1,\mathbf{x}_2\in \mathrm{Nul}(A)\Rightarrow \mathbf{x}_1+\mathbf{x}_2\in \mathrm{Nul}(A)", font_size=22).shift(DOWN * 2.45)
        self.play(Write(t2), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(t2), run_time=0.5)
        u += 0.5
        t3 = Text("Null space is closed under scaling too", font_size=28).shift(DOWN * 2.45)
        self.play(FadeIn(t3), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(t3), run_time=0.5)
        u += 0.5
        t4 = MathTex(r"\mathrm{rank}+\dim\mathrm{Nul}=n", font_size=30).shift(DOWN * 2.45)
        self.play(Write(t4), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(t4), run_time=0.5)
        u += 0.5
        o = plane.c2p(0, 0)
        d1 = Dot(plane.c2p(1.0, -0.5), color=RED)
        d2 = Dot(plane.c2p(-0.8, 0.4), color=RED)
        zd = Dot(o, color=GREEN, radius=0.12)
        self.play(FadeIn(d1), FadeIn(d2), run_time=0.5)
        u += 0.5
        self.play(Transform(d1, zd), Transform(d2, zd), run_time=0.65)
        u += 0.65
        self.wait(max(0.0, d[9] - u))

        self.play(FadeOut(d1), FadeOut(d2), FadeOut(line), FadeOut(A), FadeOut(plane), FadeOut(eq), FadeOut(title), run_time=0.55)
        self.wait(0.5)
