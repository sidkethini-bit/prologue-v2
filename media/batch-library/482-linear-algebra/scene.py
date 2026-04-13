from manim import *
import numpy as np


class MatrixComposition482Scene(Scene):
    D = [5.59, 4.97, 5.02, 4.2, 4.39, 4.23, 4.97, 5.23, 4.66, 5.79]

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
        t0 = Text("Matrix multiplication = composition", font_size=34, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.52).to_edge(UP), run_time=0.55)
        ordt = Text("Apply B first, then A. Product is A B.", font_size=28).next_to(t0, DOWN, buff=0.35)
        self.play(FadeIn(ordt), run_time=0.55)
        self.wait(d[1] - 0.55 - 0.55)

        self.play(FadeOut(ordt), run_time=0.5)
        prod = Text("Each vector runs through both maps", font_size=28)
        prod.next_to(t0, DOWN, buff=0.35)
        self.play(Write(prod), run_time=0.55)
        self.wait(d[2] - 0.5 - 0.55)

        self.play(FadeOut(prod), run_time=0.5)
        g = self.make_grid().scale(0.72).shift(DOWN * 0.1)
        self.play(Create(g), run_time=0.85)
        self.wait(d[3] - 0.5 - 0.85)

        B = np.array([[1.0, 0.4], [0.15, 1.0]])
        g1 = self.warp(g, B)
        self.play(Transform(g, g1), run_time=0.9)
        self.wait(d[4] - 0.9)

        A = np.array([[0.95, -0.42], [0.42, 0.95]])
        g2 = self.warp(g, A)
        self.play(Transform(g, g2), run_time=0.9)
        self.wait(d[5] - 0.9)

        self.play(FadeOut(g), run_time=0.5)
        g0 = self.make_grid().scale(0.72).shift(DOWN * 0.1)
        AB = A @ B
        g3 = self.warp(g0, AB)
        self.play(Create(g0), Transform(g0, g3), run_time=0.95)
        self.wait(d[6] - 0.5 - 0.95)

        self.play(FadeOut(g0), run_time=0.5)
        note = Text("Usually A B differs from B A", font_size=28, color=ORANGE)
        note.next_to(t0, DOWN, buff=0.4)
        self.play(Write(note), run_time=0.55)
        self.wait(d[7] - 0.5 - 0.55)

        self.play(FadeOut(note), run_time=0.5)
        col = MathTex(r"\text{cols}(AB) = A\,\text{cols}(B)", font_size=32)
        col.next_to(t0, DOWN, buff=0.45)
        self.play(Write(col), run_time=0.7)
        self.wait(d[8] - 0.5 - 0.7)

        self.play(FadeOut(col), run_time=0.5)
        fin = Text("One matrix packages two grid warps", font_size=28, color=GOLD)
        fin.next_to(t0, DOWN, buff=0.4)
        self.play(Write(fin), run_time=0.6)
        self.wait(d[9] - 0.5 - 0.6)

        self.play(FadeOut(fin), FadeOut(t0), run_time=0.5)
        self.wait(0.5)
