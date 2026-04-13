from manim import *
import numpy as np


class LawOfLargeNumbersCoinScene(Scene):
    D = [6.336, 6.168, 5.640, 5.976, 6.624, 6.312, 6.072, 5.952, 5.760, 6.072]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        rng = np.random.default_rng(7)
        n_max = 55
        flips = rng.integers(0, 2, size=n_max)
        prop = np.cumsum(flips) / np.arange(1, n_max + 1, dtype=float)

        ax = Axes(
            x_range=[0, n_max, 10],
            y_range=[0, 1, 0.25],
            x_length=9,
            y_length=3.2,
            axis_config={"include_tip": True, "stroke_width": 2},
        ).shift(DOWN * 0.35)

        pts = [ax.c2p(1, prop[0])]
        for k in range(1, n_max):
            pts.append(ax.c2p(k + 1, prop[k]))
        path = VMobject(color=YELLOW, stroke_width=3)
        path.set_points_as_corners(pts)

        half_line = DashedLine(ax.c2p(0, 0.5), ax.c2p(n_max, 0.5), color=BLUE, stroke_width=2)

        e = 0.0
        title = Text("Law of large numbers: coin flips", font_size=32, color=GOLD).to_edge(UP, buff=0.15)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        c1 = Text("One flip is a terrible estimate of one half", font_size=24, color=WHITE).to_edge(DOWN, buff=0.25)
        self.play(Write(c1), run_time=0.55)
        e += 0.55
        self.wseg(1, e)

        e = 0.0
        self.play(Create(ax), run_time=0.65)
        e += 0.65
        self.play(Create(half_line), run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        self.play(Create(path), run_time=0.85)
        e += 0.85
        c2 = Text("Running proportion of heads vs flip number", font_size=24, color=TEAL).move_to(c1)
        self.play(Transform(c1, c2), run_time=0.55)
        e += 0.55
        self.wseg(3, e)

        e = 0.0
        self.play(Indicate(path, scale_factor=1.01), run_time=0.65)
        e += 0.65
        self.wseg(4, e)

        e = 0.0
        c3 = Text("Early swings dampen as more flips dilute each toss", font_size=24, color=YELLOW).move_to(c1)
        self.play(Transform(c1, c3), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        c4 = Text("The path hugs y equals one half in the long run", font_size=24, color=GREEN).move_to(c1)
        self.play(Transform(c1, c4), run_time=0.55)
        e += 0.55
        self.play(Indicate(half_line, scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        c5 = Text("LLN is about level, not the bell shape of averages", font_size=24, color=WHITE).move_to(c1)
        self.play(Transform(c1, c5), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        c6 = Text("Casinos rely on huge trial counts", font_size=24, color=ORANGE).move_to(c1)
        self.play(Transform(c1, c6), run_time=0.5)
        e += 0.5
        self.wseg(8, e)

        e = 0.0
        fin = Text("Frequencies stabilize toward true probabilities", font_size=26, color=GOLD).move_to(c1)
        self.play(Transform(c1, fin), run_time=0.5)
        e += 0.5
        self.play(Indicate(path, scale_factor=1.01), run_time=0.5)
        e += 0.5
        self.wseg(9, e)
        self.wait(0.5)
