from manim import *
import numpy as np


class DeterminantVolume483Scene(Scene):
    D = [4.49, 5.4, 5.11, 4.03, 5.31, 5.19, 4.39, 5.26, 4.71, 4.99]

    def iso(self, x, y, z, s=1.1):
        return np.array([(x - y) * s, (x + y) * 0.55 * s + z * 0.65 * s, 0])

    def cube_wire(self, M=None):
        M = M if M is not None else np.eye(3)
        raw = [
            [0, 0, 0], [1, 0, 0], [0, 1, 0], [1, 1, 0],
            [0, 0, 1], [1, 0, 1], [0, 1, 1], [1, 1, 1],
        ]
        corners = [self.iso(*(M @ np.array(p, dtype=float))) for p in raw]
        idx = [
            (0, 1), (1, 3), (3, 2), (2, 0),
            (4, 5), (5, 7), (7, 6), (6, 4),
            (0, 4), (1, 5), (2, 6), (3, 7),
        ]
        lines = VGroup()
        for i, j in idx:
            lines.add(Line(corners[i], corners[j], stroke_width=2.5, color=BLUE_C))
        return lines.shift(DOWN * 0.2)

    def construct(self):
        d = self.D
        t0 = Text("Determinant and volume", font_size=40, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.5).to_edge(UP), run_time=0.55)
        u = Text("Start with a unit cube at the origin", font_size=28).next_to(t0, DOWN, buff=0.35)
        self.play(FadeIn(u), run_time=0.55)
        self.wait(d[1] - 0.55 - 0.55)

        self.play(FadeOut(u), run_time=0.5)
        ed = Text("Linear maps send edge vectors to new edges", font_size=26)
        ed.next_to(t0, DOWN, buff=0.35)
        self.play(Write(ed), run_time=0.6)
        self.wait(d[2] - 0.5 - 0.6)

        self.play(FadeOut(ed), run_time=0.5)
        c0 = self.cube_wire()
        self.play(Create(c0), run_time=0.85)
        self.wait(d[3] - 0.5 - 0.85)

        M = np.array([[1.2, 0.25, 0.1], [0.15, 0.85, 0.2], [0.05, 0.1, 1.1]])
        c1 = self.cube_wire(M)
        self.play(Transform(c0, c1), run_time=0.95)
        self.wait(d[4] - 0.95)

        vol = Text("Volume scales by absolute determinant", font_size=26, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(vol), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(vol), run_time=0.5)
        sgn = Text("Negative det flips orientation", font_size=26, color=RED).to_edge(DOWN)
        self.play(FadeIn(sgn), run_time=0.55)
        self.wait(d[6] - 0.55)

        self.play(FadeOut(sgn), run_time=0.5)
        M2 = np.diag([1.4, 0.55, 1.0])
        c2 = self.cube_wire(M2 @ M)
        self.play(Transform(c0, c2), run_time=0.9)
        self.wait(d[7] - 0.5 - 0.9)

        self.play(FadeOut(c0), run_time=0.5)
        M3 = np.array([[1.0, 1.0, 0.0], [1.0, 1.0, 0.0], [0.0, 0.0, 0.3]])
        c3 = self.cube_wire(M3)
        self.play(Create(c3), run_time=0.75)
        self.wait(d[8] - 0.75)

        self.play(FadeOut(c3), run_time=0.5)
        fin = Text("Det zero collapses volume", font_size=32, color=GOLD)
        self.play(Write(fin), run_time=0.6)
        self.wait(d[9] - 0.5 - 0.6)

        self.play(FadeOut(fin), FadeOut(t0), run_time=0.5)
        self.wait(0.5)
