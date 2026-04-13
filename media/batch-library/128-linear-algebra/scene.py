from manim import *


class Eigen128Scene(Scene):
    D = [6.00, 6.84, 7.08, 6.22, 7.08, 6.41, 6.96, 6.31, 6.94, 6.89]

    def construct(self):
        d = self.D
        M = np.array([[2.0, 0.0], [0.0, 1.5]])

        def mxv(xy):
            w = M @ np.array([xy[0], xy[1]])
            return float(w[0]), float(w[1])

        u = 0.0
        title = Text("Eigenvectors scale, not steer", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        plane = NumberPlane(x_range=[-4, 4], y_range=[-3, 3], faded_line_ratio=0.45).scale(0.55).shift(DOWN * 0.35)
        self.play(Create(plane), run_time=0.65)
        u += 0.65
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        ax = MathTex(r"A=\begin{bmatrix}2&0\\0&1.5\end{bmatrix}", font_size=32).to_corner(UR).shift(LEFT * 0.3 + DOWN * 0.4)
        self.play(Write(ax), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        lam = MathTex(r"\lambda=2\text{ on }x\text{-axis},\ \lambda=1.5\text{ on }y\text{-axis}", font_size=26).next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(lam), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        o = plane.c2p(0, 0)
        e1 = Arrow(o, plane.c2p(1.6, 0), color=RED, buff=0, stroke_width=4)
        e1p = Arrow(o, plane.c2p(*mxv((1.6, 0.0))), color=RED, buff=0, stroke_width=4)
        e1_lab = MathTex(r"\mathbf{v}", font_size=30, color=RED).next_to(e1, UP, buff=0.12)
        self.play(Create(e1), Write(e1_lab), run_time=0.55)
        u += 0.55
        self.play(Transform(e1, e1p), run_time=0.65)
        u += 0.65
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        self.play(FadeOut(e1_lab), run_time=0.5)
        u += 0.5
        e2 = Arrow(o, plane.c2p(1.0, 1.2), color=BLUE, buff=0, stroke_width=4)
        e2p = Arrow(o, plane.c2p(*mxv((1.0, 1.2))), color=BLUE, buff=0, stroke_width=4)
        self.play(Create(e2), run_time=0.55)
        u += 0.55
        self.play(Transform(e2, e2p), run_time=0.65)
        u += 0.65
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        cmp = Text("Eigen arrow: same line; generic arrow: new direction", font_size=24).shift(DOWN * 2.45)
        self.play(FadeIn(cmp), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(cmp), run_time=0.5)
        u += 0.5
        t2 = Text("Eigenvalues are stretch factors along eigen directions", font_size=26).shift(DOWN * 2.45)
        self.play(Write(t2), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(t2), run_time=0.5)
        u += 0.5
        t3 = Text("Two eigen directions often span the whole plane", font_size=26).shift(DOWN * 2.45)
        self.play(FadeIn(t3), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(t3), FadeOut(lam), run_time=0.5)
        u += 0.5
        t4 = Text("Work in eigen directions to see one scale at a time", font_size=26).shift(DOWN * 2.45)
        self.play(Write(t4), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(FadeOut(t4), FadeOut(e2), FadeOut(e1), FadeOut(ax), FadeOut(plane), FadeOut(title), run_time=0.55)
        self.wait(0.5)
