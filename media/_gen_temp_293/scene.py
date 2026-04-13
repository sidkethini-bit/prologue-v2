from manim import *
import numpy as np


class GeometricDistributionScene(Scene):
    D = [6.192, 6.696, 6.312, 6.672, 8.472, 6.672, 6.600, 6.600, 6.816, 5.640]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        p = 0.38
        kmax = 7
        ks = list(range(1, kmax + 1))
        probs = [p * ((1 - p) ** (k - 1)) for k in ks]
        mprob = max(probs)
        ax = Axes(
            x_range=[0, kmax + 1, 1],
            y_range=[0, mprob * 1.35, mprob / 3],
            x_length=8,
            y_length=3.2,
            axis_config={"include_tip": True, "stroke_width": 2},
        ).shift(DOWN * 0.45)

        bars = VGroup()
        for k, pr in zip(ks, probs):
            base = ax.c2p(k, 0)
            top = ax.c2p(k, pr)
            hgt = top[1] - base[1]
            r = Rectangle(width=0.55, height=hgt, fill_opacity=0.65, stroke_width=2, color=BLUE)
            r.move_to((base + top) / 2)
            bars.add(r)

        e = 0.0
        title = Text("Geometric: trials until first success", font_size=32, color=GOLD).to_edge(UP, buff=0.2)
        self.play(Write(title), run_time=0.6)
        e += 0.6
        self.wseg(0, e)

        e = 0.0
        note = Text("Each trial: same success chance p", font_size=26, color=WHITE).to_edge(DOWN, buff=0.25)
        self.play(Write(note), run_time=0.6)
        e += 0.6
        self.wseg(1, e)

        e = 0.0
        n2 = Text("First success on trial 1 has probability p", font_size=24, color=TEAL).move_to(note)
        self.play(Transform(note, n2), run_time=0.6)
        e += 0.6
        self.wseg(2, e)

        e = 0.0
        n3 = Text("One failure then success: (1−p)·p", font_size=24, color=YELLOW).move_to(note)
        self.play(Transform(note, n3), run_time=0.6)
        e += 0.6
        self.wseg(3, e)

        e = 0.0
        self.play(Create(ax), run_time=0.65)
        e += 0.65
        self.play(*[GrowFromCenter(b) for b in bars], run_time=1.1)
        e += 1.1
        self.wseg(4, e)

        e = 0.0
        n4 = Text("Heights decay geometrically to the right", font_size=24, color=WHITE).move_to(note)
        self.play(Transform(note, n4), run_time=0.55)
        e += 0.55
        self.play(Indicate(bars[0], scale_factor=1.08), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        n5 = Text("Right-skewed: long waits are possible but rare", font_size=24, color=WHITE).move_to(note)
        self.play(Transform(note, n5), run_time=0.55)
        e += 0.55
        self.play(Indicate(bars[-1], scale_factor=1.1), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        n6 = Text("Memoryless: after failures, the wait resets", font_size=24, color=GREEN).move_to(note)
        self.play(Transform(note, n6), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        n7 = Text("Models repeated tries until the first win", font_size=24, color=BLUE).move_to(note)
        self.play(Transform(note, n7), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Discrete waiting law for first success", font_size=28, color=GOLD).move_to(note)
        self.play(Transform(note, fin), run_time=0.55)
        e += 0.55
        self.play(Indicate(bars, scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(9, e)
        self.wait(0.5)
