from manim import *
import numpy as np


class MatrixPlaneTransformScene(Scene):
    D = [7.776, 6.408, 6.744, 7.080, 6.288, 7.248, 6.648, 6.888, 6.768, 8.016]

    def construct(self):
        d = self.D
        title = Text("Matrices transform the plane", font_size=38, color=BLUE)
        self.play(Write(title), run_time=0.8)
        self.wait(d[0] - 0.8)
        self.wait(0.65)

        self.play(title.animate.scale(0.48).to_edge(UP), run_time=0.5)
        M_shear = np.array([[1.0, 0.6], [0.0, 1.0]])
        M_rot = np.array([[0.70710678, -0.70710678], [0.70710678, 0.70710678]])

        def make_grid(mat):
            dots = []
            for gx in np.linspace(-2.0, 2.0, 9):
                for gy in np.linspace(-2.0, 2.0, 9):
                    v = mat @ np.array([gx, gy])
                    dots.append(Dot(point=[v[0], v[1], 0], radius=0.042, color=GREY_B))
            return VGroup(*dots).shift(LEFT * 0.35)

        grid0 = make_grid(np.eye(2))
        self.play(Create(grid0), run_time=1.0)
        self.wait(d[1] - 0.5 - 1.0)
        self.wait(0.65)

        mat_tex = MathTex(
            r"M=\begin{bmatrix} 1 & 0.6 \\ 0 & 1 \end{bmatrix}",
            font_size=34,
        ).to_edge(RIGHT, buff=0.32)
        self.play(Write(mat_tex), run_time=0.8)
        self.wait(d[2] - 0.8)
        self.wait(0.65)

        grid1 = make_grid(M_shear)
        self.play(ReplacementTransform(grid0, grid1), run_time=1.2)
        self.wait(d[3] - 1.2)
        self.wait(0.65)

        col = VGroup(*[grid1[i * 9 + 4] for i in range(9)])
        row = VGroup(*[grid1[4 * 9 + j] for j in range(9)])
        self.play(Indicate(col, color=YELLOW), Indicate(row, color=GREEN), run_time=0.8)
        self.wait(d[4] - 0.8)
        self.wait(0.65)

        det_lbl = MathTex(r"|\det M| \ \text{scales area}", font_size=32).to_edge(DOWN, buff=0.22)
        self.play(Write(det_lbl), run_time=0.7)
        self.wait(d[5] - 0.7)
        self.wait(0.65)

        self.play(FadeOut(det_lbl), FadeOut(mat_tex), run_time=0.5)
        mat_r = MathTex(
            r"R=\begin{bmatrix} c & -s \\ s & c \end{bmatrix}",
            font_size=34,
        ).to_edge(RIGHT, buff=0.35)
        self.play(Write(mat_r), run_time=0.8)
        self.play(FadeOut(grid1), run_time=0.5)
        grid_id = make_grid(np.eye(2))
        self.play(FadeIn(grid_id), run_time=0.6)
        grid_r = make_grid(M_rot)
        self.play(ReplacementTransform(grid_id, grid_r), run_time=1.0)
        self.wait(d[6] - 0.5 - 0.8 - 0.5 - 0.6 - 1.0)
        self.wait(0.65)

        comp = Text("Compose: apply right matrix first, then the left", font_size=26, color=TEAL).next_to(
            title, DOWN, buff=0.12
        )
        self.play(FadeIn(comp), run_time=0.6)
        self.wait(d[7] - 0.6)
        self.wait(0.65)

        self.play(FadeOut(comp), FadeOut(mat_r), run_time=0.5)
        eig = MathTex(r"M\mathbf{v}=\lambda\mathbf{v}", font_size=36, color=GOLD).to_edge(RIGHT, buff=0.3)
        arr = Arrow(ORIGIN, RIGHT * 1.8, buff=0, color=RED, stroke_width=4)
        self.play(GrowFromCenter(arr), Write(eig), run_time=0.8)
        self.wait(d[8] - 0.5 - 0.8)
        self.wait(0.65)

        self.play(FadeOut(arr), FadeOut(eig), run_time=0.5)
        fin = Text(
            "Linear maps: stretch, shear, rotate, reflect the plane",
            font_size=28,
        ).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.5 - 0.6)

        self.play(
            FadeOut(title),
            FadeOut(grid_r),
            FadeOut(fin),
            run_time=0.5,
        )
        self.wait(0.5)
