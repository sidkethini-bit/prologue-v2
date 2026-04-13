from manim import *
import numpy as np


class LinearGrid282Scene(Scene):
    D = [4.44, 4.01, 4.56, 4.3, 5.23, 5.07, 4.25, 4.25, 4.73, 5.16]

    def make_grid(self, n=7, s=0.55, color=GRAY_B):
        lines = VGroup()
        for i in range(-n, n + 1):
            x = i * s
            lines.add(
                Line(
                    np.array([-n * s, x, 0]),
                    np.array([n * s, x, 0]),
                    stroke_width=1.5,
                    color=color,
                )
            )
        for j in range(-n, n + 1):
            y = j * s
            lines.add(
                Line(
                    np.array([y, -n * s, 0]),
                    np.array([y, n * s, 0]),
                    stroke_width=1.5,
                    color=color,
                )
            )
        return lines

    def transform_grid(self, grid, M):
        out = VGroup()
        for L in grid:
            a = np.array(L.get_start()[:2])
            b = np.array(L.get_end()[:2])
            Ma = np.append(M @ a, 0)
            Mb = np.append(M @ b, 0)
            out.add(Line(Ma, Mb, stroke_width=L.stroke_width, color=L.get_stroke_color()))
        return out

    def construct(self):
        d = self.D
        t0 = Text("Linear maps fix the origin", font_size=40, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(FadeOut(t0), run_time=0.5)
        t1 = Text("Lines go to lines", font_size=40, color=BLUE).to_edge(UP)
        self.play(Write(t1), run_time=0.55)
        self.wait(d[1] - 0.5 - 0.55)

        g0 = self.make_grid().scale(0.85).shift(DOWN * 0.2)
        self.play(Create(g0), run_time=0.85)
        self.wait(d[2] - 0.85)

        self.play(Indicate(Dot(ORIGIN, color=YELLOW, radius=0.08), scale_factor=2), run_time=0.55)
        self.wait(d[3] - 0.55)

        M1 = np.array([[1.0, 0.45], [0.35, 1.1]])
        g1 = self.transform_grid(g0, M1)
        self.play(Transform(g0, g1), run_time=0.95)
        self.wait(d[4] - 0.95)

        par = Text("Parallel lines stay parallel", font_size=28).to_edge(DOWN)
        self.play(FadeIn(par), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(par), run_time=0.5)
        ori = Text("Origin stays fixed", font_size=28, color=YELLOW).to_edge(DOWN)
        self.play(FadeIn(ori), run_time=0.55)
        self.wait(d[6] - 0.5 - 0.55)

        self.play(FadeOut(ori), run_time=0.5)
        M2 = np.array([[1.0, 0.65], [0.0, 1.0]])
        g2 = self.transform_grid(g0, M2)
        self.play(Transform(g0, g2), run_time=0.95)
        self.wait(d[7] - 0.5 - 0.95)

        self.play(FadeOut(t1), run_time=0.5)
        t2 = Text("Rotation is another linear map", font_size=32, color=GREEN).to_edge(UP)
        self.play(FadeIn(t2), run_time=0.55)
        M3 = np.array([[0.88, -0.48], [0.48, 0.88]])
        g3 = self.transform_grid(g0, M3)
        self.play(Transform(g0, g3), run_time=0.95)
        self.wait(d[8] - 0.5 - 0.55 - 0.95)

        self.play(FadeOut(g0), FadeOut(t2), run_time=0.5)
        fin = Text("Grid lines reveal linear structure", font_size=30, color=GOLD)
        self.play(Write(fin), run_time=0.6)
        self.wait(d[9] - 0.5 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
