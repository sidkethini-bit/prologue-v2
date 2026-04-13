from manim import *
import numpy as np


class LawOfLargeNumbersScene(Scene):
    D = [8.15, 5.9, 6.95, 7.1, 6.42, 7.17, 6.73, 7.92, 7.4, 8.68]

    def construct(self):
        d = self.D
        rng = np.random.default_rng(0)
        n_max = 400
        flips = rng.integers(0, 2, size=n_max)
        prop = np.cumsum(flips) / np.arange(1, n_max + 1)
        axes = Axes(
            x_range=[0, n_max, 100], y_range=[0, 1, 0.2],
            x_length=9.0, y_length=3.2,
            axis_config={"font_size": 20},
        ).shift(DOWN * 0.25)
        h = DashedLine(axes.c2p(0, 0.5), axes.c2p(n_max, 0.5), color=RED, stroke_width=2)

        idxs = [1, 3, 8, 15, 30, 55, 90, 140, 200, 270, 350, n_max]
        segs = VGroup()
        for a, b in zip(idxs[:-1], idxs[1:]):
            segs.add(
                Line(
                    axes.c2p(float(a), float(prop[a - 1])),
                    axes.c2p(float(b), float(prop[b - 1])),
                    color=YELLOW,
                    stroke_width=2,
                )
            )

        t0 = Text("Law of large numbers: p̂ → p", font_size=36, color=GOLD).to_edge(UP, buff=0.28)
        self.play(Write(t0), run_time=0.95)
        self.wait(max(0.0, d[0] - 0.95))

        fair = MathTex(r"P(H)=\tfrac12 \text{ each flip}", font_size=32, color=BLUE).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(fair), run_time=0.75)
        self.wait(max(0.0, d[1] - 0.75))
        self.play(FadeOut(fair), run_time=0.5)

        early = Text("Early on, sample proportion swings wildly", font_size=26, color=ORANGE).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(early), run_time=0.68)
        self.wait(max(0.0, d[2] - 0.68))
        self.play(FadeOut(early), run_time=0.5)

        self.play(Create(axes), run_time=0.9)
        self.wait(max(0.0, d[3] - 0.9))

        for i in range(4):
            self.play(Create(segs[i]), run_time=0.5)
        self.wait(max(0.0, d[4] - 4 * 0.5))

        for i in range(4, len(segs)):
            self.play(Create(segs[i]), run_time=0.55)
        self.wait(max(0.0, d[5] - (len(segs) - 4) * 0.55))

        self.play(Create(h), run_time=0.65)
        self.wait(max(0.0, d[6] - 0.65))

        stab = Text("Large n: each new flip barely nudges p̂", font_size=26, color=GREEN).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(stab), run_time=0.7)
        self.wait(max(0.0, d[7] - 0.7))
        self.play(FadeOut(stab), run_time=0.5)

        streak = Text("Streaks happen, but rarely drag p̂ far forever", font_size=24, color=TEAL).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(streak), run_time=0.72)
        self.wait(max(0.0, d[8] - 0.72))
        self.play(FadeOut(streak), run_time=0.5)

        fin = Text("Target line p = ½ is the long-run home for p̂", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(fin), run_time=0.75)
        self.wait(max(0.0, d[9] - 0.75))

        self.play(FadeOut(t0), FadeOut(axes), FadeOut(segs), FadeOut(h), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
