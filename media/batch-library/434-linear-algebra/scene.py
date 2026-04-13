from manim import *
import numpy as np


class MatrixAddScalar434Scene(Scene):
    D = [4.49, 5.23, 5.69, 4.59, 4.47, 4.68, 5.35, 5.43, 5.76, 5.86]

    def make_grid(self, n=5, s=0.5, color=GRAY_B):
        lines = VGroup()
        for i in range(-n, n + 1):
            x = i * s
            lines.add(Line(np.array([-n * s, x, 0]), np.array([n * s, x, 0]), stroke_width=1.2, color=color))
        for j in range(-n, n + 1):
            y = j * s
            lines.add(Line(np.array([y, -n * s, 0]), np.array([y, n * s, 0]), stroke_width=1.2, color=color))
        return lines

    def warp(self, grid, M):
        out = VGroup()
        for L in grid:
            a = np.array(L.get_start()[:2])
            b = np.array(L.get_end()[:2])
            out.add(Line(np.append(M @ a, 0), np.append(M @ b, 0), stroke_width=1.2, color=L.get_stroke_color()))
        return out

    def construct(self):
        d = self.D
        t0 = Text("Matrices as plane maps", font_size=40, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.5).to_edge(UP), run_time=0.55)
        addt = Text("Addition combines outputs pointwise", font_size=28).next_to(t0, DOWN, buff=0.35)
        self.play(FadeIn(addt), run_time=0.55)
        self.wait(d[1] - 0.55 - 0.55)

        self.play(FadeOut(addt), run_time=0.5)
        sct = Text("Scalar multiplication rescales the map", font_size=28, color=TEAL)
        sct.next_to(t0, DOWN, buff=0.35)
        self.play(Write(sct), run_time=0.6)
        self.wait(d[2] - 0.5 - 0.6)

        self.play(FadeOut(sct), run_time=0.5)
        g = self.make_grid().scale(0.75).shift(DOWN * 0.15)
        self.play(Create(g), run_time=0.85)
        self.wait(d[3] - 0.5 - 0.85)

        Ma = np.array([[1.0, 0.35], [0.2, 1.0]])
        ga = self.warp(g, Ma)
        self.play(Transform(g, ga), run_time=0.9)
        self.wait(d[4] - 0.9)

        self.play(
            g.animate.set_color(BLUE_C),
            run_time=0.55,
        )
        self.wait(d[5] - 0.55)

        Mb = np.array([[1.0, -0.2], [0.45, 1.0]])
        gb = self.warp(self.make_grid().scale(0.75).shift(DOWN * 0.15), Mb)
        self.play(Transform(g, gb), run_time=0.9)
        self.wait(d[6] - 0.9)

        Mc = 1.55 * np.eye(2)
        gc = self.warp(self.make_grid().scale(0.75).shift(DOWN * 0.15), Mc @ Mb)
        self.play(Transform(g, gc), run_time=0.9)
        self.wait(d[7] - 0.9)

        Md = 0.65 * np.eye(2)
        gd = self.warp(self.make_grid().scale(0.75).shift(DOWN * 0.15), Md @ Mb)
        self.play(Transform(g, gd), run_time=0.9)
        self.wait(d[8] - 0.9)

        self.play(FadeOut(g), run_time=0.5)
        fin = Text("Add and scale matrices like vector operations", font_size=26, color=GOLD)
        fin.next_to(t0, DOWN, buff=0.4)
        self.play(Write(fin), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(FadeOut(fin), FadeOut(t0), run_time=0.5)
        self.wait(0.5)
