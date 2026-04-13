from manim import *
import numpy as np


class CentralLimitTheoremScene(Scene):
    D = [7.7, 8.0, 8.22, 7.92, 7.55, 7.48, 9.05, 8.07, 7.7, 7.62]

    def construct(self):
        d = self.D
        t0 = Text("Central Limit Theorem: means become normal", font_size=34, color=GOLD).to_edge(UP, buff=0.3)
        self.play(Write(t0), run_time=1.0)
        self.wait(max(0.0, d[0] - 1.0))

        pop = BarChart(
            [0.52, 0.28, 0.12, 0.08],
            bar_names=["0", "1", "2", "3"],
            y_range=[0, 0.6, 0.1],
            x_length=5.5,
            y_length=2.8,
        ).shift(DOWN * 0.15)
        cap = Text("Skewed population histogram", font_size=26, color=BLUE).to_edge(DOWN, buff=0.35)
        self.play(Create(pop), FadeIn(cap), run_time=1.1)
        self.wait(max(0.0, d[1] - 1.1))

        s1 = Text("Draw a sample; compute its mean", font_size=28, color=WHITE).to_edge(DOWN, buff=0.32)
        self.play(ReplacementTransform(cap, s1), run_time=0.65)
        self.wait(max(0.0, d[2] - 0.65))

        s2 = Text("Repeat: many sample means form a new distribution", font_size=24, color=TEAL).to_edge(DOWN, buff=0.28)
        self.play(ReplacementTransform(s1, s2), run_time=0.75)
        self.wait(max(0.0, d[3] - 0.75))

        means = BarChart(
            [0.02, 0.06, 0.14, 0.22, 0.26, 0.18, 0.08, 0.04],
            bar_names=[" ", " ", " ", " ", " ", " ", " ", " "],
            y_range=[0, 0.35, 0.05],
            x_length=6.5,
            y_length=2.8,
        ).shift(DOWN * 0.15)
        self.play(ReplacementTransform(pop, means), run_time=1.15)
        self.wait(max(0.0, d[4] - 1.15))

        s3 = Text("At first the mean-cloud can look lumpy", font_size=26, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(ReplacementTransform(s2, s3), run_time=0.7)
        self.wait(max(0.0, d[5] - 0.7))

        s4 = Text("Larger n averages out individual noise", font_size=26, color=GREEN).to_edge(DOWN, buff=0.3)
        self.play(ReplacementTransform(s3, s4), run_time=0.7)
        self.wait(max(0.0, d[6] - 0.7))

        s5 = MathTex(r"\text{Spread of }\bar X\ \text{shrinks like }\sigma/\sqrt{n}", font_size=28, color=YELLOW).to_edge(DOWN, buff=0.32)
        self.play(ReplacementTransform(s4, s5), run_time=0.75)
        self.wait(max(0.0, d[7] - 0.75))

        means2 = BarChart(
            [0.01, 0.04, 0.12, 0.22, 0.32, 0.22, 0.07, 0.02],
            bar_names=[" ", " ", " ", " ", " ", " ", " ", " "],
            y_range=[0, 0.4, 0.05],
            x_length=6.5,
            y_length=2.8,
        ).shift(DOWN * 0.15)
        self.play(ReplacementTransform(means, means2), run_time=1.05)
        self.wait(max(0.0, d[8] - 1.05))

        s6 = MathTex(r"\mathrm{Var}(\bar X)=\sigma^2/n", font_size=32, color=MAROON_B).to_edge(DOWN, buff=0.35)
        self.play(ReplacementTransform(s5, s6), run_time=0.85)
        self.wait(max(0.0, d[9] - 0.85))

        self.play(FadeOut(t0), FadeOut(means2), FadeOut(s6), run_time=0.5)
        self.wait(0.5)
