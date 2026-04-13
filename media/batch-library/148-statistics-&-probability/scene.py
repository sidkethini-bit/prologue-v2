from manim import *
import numpy as np


class CorrelationCausationScene(Scene):
    D = [8.45, 8.3, 7.4, 8.22, 8.0, 7.62, 7.03, 7.85, 7.62, 6.65]

    def construct(self):
        d = self.D
        a1 = Axes(x_range=[0, 5, 1], y_range=[0, 5, 1], x_length=3.2, y_length=2.4, axis_config={"font_size": 18}).shift(LEFT * 3.2 + UP * 0.2)
        a2 = Axes(x_range=[0, 5, 1], y_range=[0, 5, 1], x_length=3.2, y_length=2.4, axis_config={"font_size": 18}).shift(RIGHT * 3.2 + UP * 0.2)
        rng = np.random.default_rng(4)
        xs = np.linspace(0.4, 4.6, 14)
        y1 = 0.5 * xs + 0.8 + rng.normal(0, 0.35, len(xs))
        y2 = 0.55 * xs + 0.5 + rng.normal(0, 0.4, len(xs))
        d1 = VGroup(*[Dot(a1.c2p(float(xs[i]), float(y1[i])), radius=0.06, color=BLUE) for i in range(len(xs))])
        d2 = VGroup(*[Dot(a2.c2p(float(xs[i]), float(y2[i])), radius=0.06, color=GREEN) for i in range(len(xs))])

        t0 = Text("Correlation ≠ causation", font_size=40, color=GOLD).to_edge(UP, buff=0.3)
        self.play(Write(t0), run_time=0.95)
        self.wait(max(0.0, d[0] - 0.95))

        self.play(Create(a1), Create(a2), FadeIn(d1), FadeIn(d2), run_time=1.15)
        l1 = Text("Ice cream vs pool visits", font_size=22, color=BLUE).next_to(a1, DOWN, buff=0.15)
        l2 = Text("Shoe size vs reading (kids)", font_size=22, color=GREEN).next_to(a2, DOWN, buff=0.15)
        self.play(FadeIn(l1), FadeIn(l2), run_time=0.65)
        self.wait(max(0.0, d[1] - 1.15 - 0.65))

        na = Text("Naive: ‘x causes y’ from the cloud alone", font_size=24, color=RED).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(na), run_time=0.75)
        self.wait(max(0.0, d[2] - 0.75))
        self.play(FadeOut(na), run_time=0.5)

        lurk = Text("Lurker: hot weather → swimming AND ice cream", font_size=22, color=YELLOW).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(lurk), run_time=0.8)
        self.wait(max(0.0, d[3] - 0.8))
        self.play(FadeOut(lurk), run_time=0.5)

        age = Text("Age lifts both shoe size and reading scores", font_size=24, color=TEAL).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(age), run_time=0.75)
        self.wait(max(0.0, d[4] - 0.75))
        self.play(FadeOut(age), run_time=0.5)

        pat = Text("Hidden factor aligns x and y without direct effect", font_size=24, color=WHITE).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(pat), run_time=0.75)
        self.wait(max(0.0, d[5] - 0.75))
        self.play(FadeOut(pat), run_time=0.5)

        scat = Text("Scatter shows association only", font_size=28, color=MAROON_B).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(scat), run_time=0.7)
        self.wait(max(0.0, d[6] - 0.7))
        self.play(FadeOut(scat), run_time=0.5)

        ask = Text("Ask what third variables move both axes", font_size=26, color=ORANGE).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(ask), run_time=0.72)
        self.wait(max(0.0, d[7] - 0.72))
        self.play(FadeOut(ask), run_time=0.5)

        cau = Text("Causation needs design, control, or mechanism", font_size=24, color=GREEN).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(cau), run_time=0.75)
        self.wait(max(0.0, d[8] - 0.75))
        self.play(FadeOut(cau), run_time=0.5)

        fin = Text("Correlation flags follow-up — not a causal license", font_size=24, color=GOLD).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(fin), run_time=0.8)
        self.wait(max(0.0, d[9] - 0.8))

        self.play(FadeOut(t0), FadeOut(a1), FadeOut(a2), FadeOut(d1), FadeOut(d2), FadeOut(l1), FadeOut(l2), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
