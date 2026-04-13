from manim import *
import numpy as np


class Eigenvector484Scene(Scene):
    D = [4.95, 5.62, 4.37, 4.73, 4.97, 4.75, 4.13, 4.25, 4.47, 5.33]

    def construct(self):
        d = self.D
        t0 = Text("Eigenvectors stay on their span line", font_size=32, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.52).to_edge(UP), run_time=0.55)
        e1 = Text("A only scales them along the same line", font_size=26).next_to(t0, DOWN, buff=0.35)
        self.play(FadeIn(e1), run_time=0.55)
        self.wait(d[1] - 0.55 - 0.55)

        self.play(FadeOut(e1), run_time=0.5)
        ax = Axes(x_range=(-3, 3), y_range=(-2.5, 2.5), x_length=6, y_length=4).shift(DOWN * 0.2)
        L1 = Line(ax.c2p(-2.8, -1.4), ax.c2p(2.8, 1.4), color=GRAY, stroke_width=2)
        L2 = DashedLine(ax.c2p(-2.5, 1.6), ax.c2p(2.5, -1.6), color=GRAY, stroke_width=2)
        self.play(Create(ax), Create(L1), Create(L2), run_time=0.85)
        self.wait(d[2] - 0.5 - 0.85)

        v0 = Arrow(ax.c2p(0, 0), ax.c2p(1.2, 0.55), buff=0, color=YELLOW, stroke_width=4)
        self.play(GrowFromCenter(v0), run_time=0.65)
        self.wait(d[3] - 0.65)

        A = np.array([[1.4, 0.35], [0.35, 1.1]])
        end = A @ np.array([1.2, 0.55])
        v1 = Arrow(ax.c2p(0, 0), ax.c2p(float(end[0]), float(end[1])), buff=0, color=ORANGE, stroke_width=4)
        self.play(Transform(v0, v1), run_time=0.85)
        self.wait(d[4] - 0.85)

        self.play(Indicate(L1, scale_factor=1.02), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(v0), run_time=0.5)
        ev = Arrow(ax.c2p(0, 0), ax.c2p(1.5, 0.75), buff=0, color=GREEN, stroke_width=5)
        self.play(GrowFromCenter(ev), run_time=0.55)
        self.wait(d[6] - 0.5 - 0.55)

        end2 = A @ np.array([1.5, 0.75])
        ev2 = Arrow(ax.c2p(0, 0), ax.c2p(float(end2[0]), float(end2[1])), buff=0, color=GREEN, stroke_width=5)
        self.play(Transform(ev, ev2), run_time=0.75)
        self.wait(d[7] - 0.5 - 0.75)

        self.play(FadeOut(ev), run_time=0.5)
        off = Arrow(ax.c2p(0, 0), ax.c2p(0.9, -1.1), buff=0, color=PURPLE, stroke_width=4)
        end3 = A @ np.array([0.9, -1.1])
        off2 = Arrow(ax.c2p(0, 0), ax.c2p(float(end3[0]), float(end3[1])), buff=0, color=PURPLE, stroke_width=4)
        self.play(GrowFromCenter(off), run_time=0.55)
        self.play(Transform(off, off2), run_time=0.75)
        self.wait(d[8] - 0.5 - 0.55 - 0.75)

        self.play(FadeOut(off), FadeOut(L1), FadeOut(L2), FadeOut(ax), run_time=0.5)
        fin = Text("Eigen directions are invariant lines", font_size=30, color=GOLD)
        self.play(Write(fin), run_time=0.6)
        self.wait(d[9] - 0.5 - 0.6)

        self.play(FadeOut(fin), FadeOut(t0), run_time=0.5)
        self.wait(0.5)
