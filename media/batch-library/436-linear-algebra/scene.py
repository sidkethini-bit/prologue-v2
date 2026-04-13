from manim import *
import numpy as np


class LeastSquares436Scene(Scene):
    D = [5.02, 4.73, 4.37, 6.0, 4.44, 4.2, 5.28, 5.35, 5.5, 4.9]

    def construct(self):
        d = self.D
        t0 = Text("Least squares", font_size=44, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.5).to_edge(UP), run_time=0.55)
        btxt = Text("b may lie outside the column space", font_size=26).next_to(t0, DOWN, buff=0.35)
        self.play(FadeIn(btxt), run_time=0.55)
        self.wait(d[1] - 0.55 - 0.55)

        self.play(FadeOut(btxt), run_time=0.5)
        minp = Text("Minimize the length of b minus A x", font_size=26)
        minp.next_to(t0, DOWN, buff=0.35)
        self.play(Write(minp), run_time=0.6)
        self.wait(d[2] - 0.5 - 0.6)

        self.play(FadeOut(minp), run_time=0.5)
        ax = Axes(x_range=[0, 4], y_range=[0, 3.5], x_length=5.5, y_length=3.8).shift(DOWN * 0.15 + LEFT * 0.2)
        col_line = Line(ax.c2p(0, 0), ax.c2p(3.2, 2.4), color=GRAY, stroke_width=3)
        bvec = Arrow(ax.c2p(0, 0), ax.c2p(2.6, 2.9), buff=0, color=YELLOW, stroke_width=5)
        self.play(Create(ax), Create(col_line), GrowFromCenter(bvec), run_time=0.9)
        self.wait(d[3] - 0.5 - 0.9)

        foot = Dot(ax.c2p(2.2, 1.65), color=GREEN, radius=0.1)
        proj = Arrow(ax.c2p(0, 0), ax.c2p(2.2, 1.65), buff=0, color=GREEN, stroke_width=5)
        dash = DashedLine(ax.c2p(2.6, 2.9), ax.c2p(2.2, 1.65), color=WHITE)
        self.play(FadeIn(foot), GrowFromCenter(proj), Create(dash), run_time=0.85)
        self.wait(d[4] - 0.85)

        self.play(Indicate(dash, scale_factor=1.05), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(dash), FadeOut(foot), FadeOut(proj), FadeOut(bvec), FadeOut(col_line), FadeOut(ax), run_time=0.5)
        res = Text("Residual is orthogonal to every column", font_size=26)
        res.next_to(t0, DOWN, buff=0.35)
        self.play(Write(res), run_time=0.6)
        self.wait(d[6] - 0.5 - 0.6)

        self.play(FadeOut(res), run_time=0.5)
        neq = MathTex(r"A^{\mathsf{T}}(b - A\hat{x}) = 0", font_size=32)
        neq.next_to(t0, DOWN, buff=0.45)
        self.play(Write(neq), run_time=0.75)
        self.wait(d[7] - 0.5 - 0.75)

        self.play(FadeOut(neq), run_time=0.5)
        fin1 = Text("Normal equations encode orthogonality", font_size=28, color=TEAL)
        fin1.next_to(t0, DOWN, buff=0.35)
        self.play(FadeIn(fin1), run_time=0.55)
        self.wait(d[8] - 0.5 - 0.55)

        self.play(FadeOut(fin1), run_time=0.5)
        fin2 = Text("Projection gives the least squares fit", font_size=28, color=GOLD)
        fin2.next_to(t0, DOWN, buff=0.35)
        self.play(Write(fin2), run_time=0.6)
        self.wait(d[9] - 0.5 - 0.6)

        self.play(FadeOut(fin2), FadeOut(t0), run_time=0.5)
        self.wait(0.5)
