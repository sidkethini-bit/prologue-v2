from manim import *
import numpy as np


class OrthogonalProjection486Scene(Scene):
    D = [4.95, 5.43, 4.51, 5.86, 4.47, 4.25, 5.16, 5.47, 4.95, 5.98]

    def construct(self):
        d = self.D
        t0 = Text("Orthogonal projection", font_size=42, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.52).to_edge(UP), run_time=0.55)
        s1 = Text("Split y into parallel and perpendicular parts", font_size=26).next_to(t0, DOWN, buff=0.32)
        self.play(FadeIn(s1), run_time=0.55)
        self.wait(d[1] - 0.55 - 0.55)

        self.play(FadeOut(s1), run_time=0.5)
        s2 = Text("Parallel piece lies in the subspace", font_size=28)
        s2.next_to(t0, DOWN, buff=0.32)
        self.play(Write(s2), run_time=0.55)
        self.wait(d[2] - 0.5 - 0.55)

        self.play(FadeOut(s2), run_time=0.5)
        s3 = Text("Perpendicular piece meets the space at right angles", font_size=24)
        s3.next_to(t0, DOWN, buff=0.28)
        self.play(FadeIn(s3), run_time=0.6)
        self.wait(d[3] - 0.5 - 0.6)

        self.play(FadeOut(s3), run_time=0.5)
        ax = Axes(x_range=(-0.5, 4), y_range=(-0.5, 3.5), x_length=6, y_length=3.8).shift(DOWN * 0.1)
        L = Line(ax.c2p(0, 0), ax.c2p(3.5, 2.0), color=GRAY, stroke_width=3)
        self.play(Create(ax), Create(L), run_time=0.85)
        self.wait(d[4] - 0.5 - 0.85)

        yv = Arrow(ax.c2p(0, 0), ax.c2p(2.8, 2.7), buff=0, color=YELLOW, stroke_width=5)
        self.play(GrowFromCenter(yv), run_time=0.65)
        self.wait(d[5] - 0.65)

        t = 2.8 * 2.0 + 2.7 * 3.5
        t = t / (2.0 * 2.0 + 3.5 * 3.5)
        px, py = 2.0 * t, 3.5 * t
        proj = Arrow(ax.c2p(0, 0), ax.c2p(px, py), buff=0, color=GREEN, stroke_width=5)
        drop = DashedLine(ax.c2p(2.8, 2.7), ax.c2p(px, py), color=WHITE)
        self.play(GrowFromCenter(proj), Create(drop), run_time=0.85)
        self.wait(d[6] - 0.85)

        self.play(Indicate(drop, scale_factor=1.05), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(drop), FadeOut(proj), FadeOut(yv), FadeOut(L), FadeOut(ax), run_time=0.5)
        hi = Text("Same picture for planes in higher dimensions", font_size=26)
        hi.next_to(t0, DOWN, buff=0.35)
        self.play(Write(hi), run_time=0.6)
        self.wait(d[8] - 0.5 - 0.6)

        self.play(FadeOut(hi), run_time=0.5)
        fin = Text("Parallel plus perpendicular rebuilds y", font_size=28, color=GOLD)
        fin.next_to(t0, DOWN, buff=0.35)
        self.play(Write(fin), run_time=0.6)
        self.wait(d[9] - 0.5 - 0.6)

        self.play(FadeOut(fin), FadeOut(t0), run_time=0.5)
        self.wait(0.5)
