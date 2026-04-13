from manim import *
import numpy as np


class SpectralTheorem283Scene(Scene):
    D = [5.26, 4.27, 4.71, 5.19, 5.09, 4.73, 5.33, 4.75, 5.02, 6.34]

    def construct(self):
        d = self.D
        t0 = Text("Symmetric matrices: orthogonal eigenbasis", font_size=32, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.55).to_edge(UP), run_time=0.55)
        spec = Text("Spectral theorem", font_size=36, color=YELLOW).next_to(t0, DOWN, buff=0.4)
        self.play(FadeIn(spec), run_time=0.55)
        self.wait(d[1] - 0.55 - 0.55)

        self.play(FadeOut(spec), run_time=0.5)
        S = MathTex(r"S = S^{\mathsf{T}}", font_size=44)
        S.next_to(t0, DOWN, buff=0.45)
        self.play(Write(S), run_time=0.6)
        self.wait(d[2] - 0.5 - 0.6)

        self.play(FadeOut(S), run_time=0.5)
        ev = Text("Real eigenvalues, orthogonal eigenvectors", font_size=26)
        ev.next_to(t0, DOWN, buff=0.35)
        self.play(Write(ev), run_time=0.65)
        self.wait(d[3] - 0.5 - 0.65)

        self.play(FadeOut(ev), run_time=0.5)
        ax = Axes(x_range=(-2, 2), y_range=(-2, 2), x_length=4, y_length=4).shift(DOWN * 0.35)
        v1 = Arrow(ORIGIN, np.array([1.4, 0.9, 0]), buff=0, color=GREEN, stroke_width=4)
        v2 = Arrow(ORIGIN, np.array([-0.65, 1.35, 0]), buff=0, color=ORANGE, stroke_width=4)
        grp = VGroup(ax, v1, v2).shift(DOWN * 0.15)
        self.play(Create(ax), GrowFromCenter(v1), GrowFromCenter(v2), run_time=0.85)
        self.wait(d[4] - 0.5 - 0.85)

        self.play(Indicate(v1, scale_factor=1.08), Indicate(v2, scale_factor=1.08), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(grp), run_time=0.5)
        decomp = MathTex(r"S = Q D Q^{\mathsf{T}}", font_size=40)
        decomp.next_to(t0, DOWN, buff=0.5)
        self.play(Write(decomp), run_time=0.7)
        self.wait(d[6] - 0.5 - 0.7)

        self.play(FadeOut(decomp), run_time=0.5)
        qtxt = Text("Columns of Q are orthonormal eigenvectors", font_size=26)
        qtxt.next_to(t0, DOWN, buff=0.35)
        self.play(FadeIn(qtxt), run_time=0.55)
        self.wait(d[7] - 0.5 - 0.55)

        self.play(FadeOut(qtxt), run_time=0.5)
        dtxt = Text("Diagonal D holds the eigenvalues", font_size=28, color=TEAL)
        dtxt.next_to(t0, DOWN, buff=0.35)
        self.play(Write(dtxt), run_time=0.55)
        self.wait(d[8] - 0.5 - 0.55)

        self.play(FadeOut(dtxt), run_time=0.5)
        fin = Text("Orthogonal axes, separate stretches along each", font_size=26, color=GOLD)
        fin.next_to(t0, DOWN, buff=0.35)
        self.play(Write(fin), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(FadeOut(fin), FadeOut(t0), run_time=0.5)
        self.wait(0.5)
