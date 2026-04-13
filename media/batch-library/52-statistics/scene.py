from manim import *
import numpy as np


class BinomialBarChartScene(Scene):
    D = [7.608, 4.416, 5.856, 6.792, 5.016, 4.992, 6.432, 7.008]

    def construct(self):
        d = self.D
        sil = 0.55

        from math import comb

        n_flips = 4
        probs = np.array([comb(n_flips, k) for k in range(n_flips + 1)]) / (2 ** n_flips)

        # seg 0
        t0 = Text("Fair coin, n flips", font_size=40, color=GOLD).to_edge(UP, buff=0.35)
        s0 = Text("Independent, P(heads) = one half each flip", font_size=26, color=WHITE).next_to(t0, DOWN, buff=0.2)
        self.play(Write(t0), FadeIn(s0), run_time=1.8)
        self.wait(max(0.05, d[0] - 1.8))
        self.play(FadeOut(t0), FadeOut(s0), run_time=sil)

        # seg 1
        cap = Text("Number of heads is random: zero through n", font_size=28, color=BLUE).to_edge(UP, buff=0.4)
        self.play(Write(cap), run_time=1.2)
        self.wait(max(0.05, d[1] - 1.2))
        self.play(FadeOut(cap), run_time=sil)

        # seg 2
        cap2 = Text("For n equals four, counts zero through four heads", font_size=26, color=WHITE).to_edge(UP, buff=0.4)
        self.play(Write(cap2), run_time=1.1)
        self.wait(max(0.05, d[2] - 1.1))
        self.play(FadeOut(cap2), run_time=sil)

        # seg 3 — formula
        cap3 = MathTex(r"P(k)=\binom{n}{k}\big/\,2^n", font_size=36, color=YELLOW).to_edge(UP, buff=0.35)
        self.play(Write(cap3), run_time=1.5)
        self.wait(max(0.05, d[3] - 1.5))
        self.play(FadeOut(cap3), run_time=sil)

        # seg 4
        cap4 = Text("Those probabilities add to one", font_size=32, color=GREEN).to_edge(UP, buff=0.4)
        self.play(Write(cap4), run_time=0.95)
        self.wait(max(0.05, d[4] - 0.95))
        self.play(FadeOut(cap4), run_time=sil)

        # seg 5 — axes + bars (bar chart intro)
        axes = Axes(
            x_range=[-0.5, 4.5, 1],
            y_range=[0, 0.45, 0.1],
            x_length=7.0,
            y_length=3.8,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.35)
        axl = axes.get_axis_labels(x_label=r"k\text{ heads}", y_label=r"P(k)")
        self.play(Create(axes), Write(axl), run_time=1.1)
        cap5 = Text("Each bar height is the chance of k heads", font_size=24, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap5), run_time=1.0)
        bar_w = 0.55
        colors = [BLUE, TEAL, GREEN, GOLD, ORANGE]
        bars = VGroup()
        for k in range(5):
            pk = float(probs[k])
            p_bot = axes.c2p(k, 0)
            p_top = axes.c2p(k, pk)
            h_pix = max(p_top[1] - p_bot[1], 0.08)
            rect = Rectangle(
                width=bar_w,
                height=h_pix,
                fill_color=colors[k],
                fill_opacity=0.85,
                stroke_width=1,
                stroke_color=WHITE,
            )
            rect.move_to(np.array([p_bot[0], p_bot[1] + h_pix / 2, 0]))
            bars.add(rect)
        # grow bars one by one
        rt = 0.55
        for i, brect in enumerate(bars):
            self.play(GrowFromEdge(brect, DOWN), run_time=rt)
        self.wait(max(0.05, d[5] - 1.1 - 1.0 - 5 * rt))
        self.play(FadeOut(cap5), run_time=sil)

        # seg 6 — shape
        cap6 = Text("Middle counts taller; extremes rarer", font_size=24, color=TEAL).to_edge(DOWN, buff=0.35)
        self.play(Write(cap6), run_time=1.0)
        self.wait(max(0.05, d[6] - 1.0))
        self.play(FadeOut(cap6), run_time=sil)

        # seg 7
        fin = Text(
            "The binomial stacks coin-flip randomness into one picture",
            font_size=24,
            color=GOLD,
            line_spacing=1.05,
        ).to_edge(UP, buff=0.45)
        self.play(Write(fin), run_time=1.6)
        self.wait(max(0.05, d[7] - 1.6))
        self.play(FadeOut(fin), FadeOut(axes), FadeOut(axl), FadeOut(bars), run_time=0.85)
