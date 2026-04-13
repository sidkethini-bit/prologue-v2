from manim import *
import numpy as np


class ConfidenceIntervalScene(Scene):
    D = [8.07, 7.85, 6.88, 7.48, 8.97, 8.9, 9.43, 7.03, 6.73, 8.3]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[2, 8, 1], y_range=[0, 6, 1],
            x_length=9.0, y_length=4.0,
            axis_config={"include_tip": False, "font_size": 22},
        ).shift(DOWN * 0.2)
        true_mu = 5.0
        vline = DashedLine(axes.c2p(true_mu, 0), axes.c2p(true_mu, 6), color=RED, stroke_width=3)
        vlab = MathTex(r"\mu", font_size=32, color=RED).next_to(axes.c2p(true_mu, 0), DOWN, buff=0.2)

        t0 = Text("Confidence intervals from repeated samples", font_size=34, color=BLUE).to_edge(UP, buff=0.3)
        self.play(Write(t0), run_time=0.95)
        self.wait(max(0.0, d[0] - 0.95))

        self.play(Create(axes), Create(vline), FadeIn(vlab), run_time=1.05)
        self.wait(max(0.0, d[1] - 1.05))

        rng = np.random.default_rng(7)
        centers = true_mu + rng.normal(0, 0.55, size=12)
        m = 0.42
        lines = VGroup()
        hits = []
        for i, c in enumerate(centers):
            lo, hi = c - m, c + m
            hit = lo <= true_mu <= hi
            hits.append(hit)
            col = GREEN if hit else ORANGE
            y = 0.45 + i * 0.48
            ln = Line(axes.c2p(lo, y), axes.c2p(hi, y), color=col, stroke_width=4)
            lines.add(ln)

        s2 = Text("Each interval: sample mean ± margin", font_size=26, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(s2), run_time=0.65)
        self.wait(max(0.0, d[2] - 0.65))
        self.play(FadeOut(s2), run_time=0.5)

        for ln in lines:
            self.play(Create(ln), run_time=0.35)
        self.wait(max(0.0, d[3] - len(lines) * 0.35))

        s4 = Text("Green hits μ; orange misses this time", font_size=26, color=TEAL).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(s4), run_time=0.7)
        self.wait(max(0.0, d[4] - 0.7))
        self.play(FadeOut(s4), run_time=0.5)

        s5 = Text("Many runs: hit rate → confidence level (long run)", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(s5), run_time=0.8)
        self.wait(max(0.0, d[5] - 0.8))
        self.play(FadeOut(s5), run_time=0.5)

        s6 = Text("Not ‘probability this one interval is right’", font_size=24, color=ORANGE).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(s6), run_time=0.75)
        self.wait(max(0.0, d[6] - 0.75))
        self.play(FadeOut(s6), run_time=0.5)

        s7 = Text("Wider intervals hit more often but say less", font_size=26, color=GREEN).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(s7), run_time=0.7)
        self.wait(max(0.0, d[7] - 0.7))
        self.play(FadeOut(s7), run_time=0.5)

        s8 = Text("More data narrows margins if the model holds", font_size=24, color=WHITE).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(s8), run_time=0.75)
        self.wait(max(0.0, d[8] - 0.75))
        self.play(FadeOut(s8), run_time=0.5)

        s9 = Text("Honest uncertainty: many guesses, one true μ", font_size=24, color=GOLD).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(s9), run_time=0.8)
        self.wait(max(0.0, d[9] - 0.8))

        self.play(FadeOut(t0), FadeOut(axes), FadeOut(vline), FadeOut(vlab), FadeOut(lines), FadeOut(s9), run_time=0.5)
        self.wait(0.5)
