from manim import *
import math
import numpy as np


class PoissonScene(Scene):
    D = [8.0, 7.33, 8.07, 7.03, 7.4, 7.85, 6.88, 7.7, 7.7, 7.62]

    def construct(self):
        d = self.D
        lam = 2.8
        kvals = list(range(0, 9))
        probs = [np.exp(-lam) * (lam ** k) / float(math.factorial(k)) for k in kvals]
        bc = BarChart(
            probs,
            bar_names=[str(k) for k in kvals],
            y_range=[0, 0.35, 0.05],
            x_length=7.5,
            y_length=2.8,
        ).shift(DOWN * 0.35)
        tl = NumberLine(x_range=[0, 10, 1], length=8, include_numbers=True, font_size=20).shift(UP * 1.85)
        rng = np.random.default_rng(3)
        evts = np.sort(rng.uniform(0.3, 9.7, size=7))
        marks = VGroup(*[Dot(tl.n2p(float(x)), color=RED, radius=0.08) for x in evts])

        t0 = Text("Poisson: rare events in a fixed window", font_size=34, color=GOLD).to_edge(UP, buff=0.12)
        self.play(Write(t0), run_time=0.9)
        self.wait(max(0.0, d[0] - 0.9))

        win = Text("Slice time into tiny independent slots", font_size=26, color=BLUE).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(win), run_time=0.7)
        self.wait(max(0.0, d[1] - 0.7))
        self.play(FadeOut(win), run_time=0.5)

        lr = MathTex(r"\lambda=\text{expected count in window}", font_size=28, color=GREEN).to_edge(DOWN, buff=0.32)
        self.play(Write(lr), run_time=0.85)
        self.wait(max(0.0, d[2] - 0.85))
        self.play(FadeOut(lr), run_time=0.5)

        self.play(Create(tl), FadeIn(marks), run_time=1.0)
        self.wait(max(0.0, d[3] - 1.0))

        self.play(Create(bc), run_time=1.05)
        self.wait(max(0.0, d[4] - 1.05))

        tail = Text("Large counts are exponentially unlikely when events are rare", font_size=22, color=ORANGE).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(tail), run_time=0.78)
        self.wait(max(0.0, d[5] - 0.78))
        self.play(FadeOut(tail), run_time=0.5)

        mv = MathTex(r"E[X]=\mathrm{Var}(X)=\lambda", font_size=30, color=YELLOW).to_edge(DOWN, buff=0.32)
        self.play(Write(mv), run_time=0.85)
        self.wait(max(0.0, d[6] - 0.85))
        self.play(FadeOut(mv), run_time=0.5)

        grow = Text("Larger λ shifts the histogram right and smooths it", font_size=24, color=TEAL).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(grow), run_time=0.72)
        self.wait(max(0.0, d[7] - 0.72))
        self.play(FadeOut(grow), run_time=0.5)

        ex = Text("Calls, defects, meteors: sparse independent arrivals", font_size=22, color=WHITE).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(ex), run_time=0.75)
        self.wait(max(0.0, d[8] - 0.75))
        self.play(FadeOut(ex), run_time=0.5)

        fin = Text("Bars show P(k events); λ sets the burst rate", font_size=24, color=MAROON_B).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(fin), run_time=0.78)
        self.wait(max(0.0, d[9] - 0.78))

        self.play(FadeOut(t0), FadeOut(tl), FadeOut(marks), FadeOut(bc), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
