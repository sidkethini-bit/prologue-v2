from manim import *
import numpy as np


class HypothesisTestScene(Scene):
    D = [7.55, 7.1, 6.88, 8.0, 5.23, 7.78, 8.22, 8.15, 8.38, 8.9]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[-4, 4, 1], y_range=[0, 0.5, 0.1],
            x_length=9.0, y_length=2.8,
            axis_config={"font_size": 22},
        ).shift(DOWN * 0.35)
        mu, sig = 0.0, 1.0
        f = lambda x: np.exp(-0.5 * ((x - mu) / sig) ** 2) / (sig * np.sqrt(2 * np.pi))
        graph = axes.plot(f, x_range=[-4, 4], color=BLUE)

        t0 = Text("Hypothesis test: statistic vs rejection region", font_size=32, color=GOLD).to_edge(UP, buff=0.28)
        self.play(Write(t0), run_time=0.95)
        self.wait(max(0.0, d[0] - 0.95))

        self.play(Create(axes), Create(graph), run_time=1.05)
        self.wait(max(0.0, d[1] - 1.05))

        left = axes.get_area(graph, x_range=(-4, -1.96), color=RED, opacity=0.45)
        right = axes.get_area(graph, x_range=(1.96, 4), color=RED, opacity=0.45)
        self.play(FadeIn(left), FadeIn(right), run_time=0.95)
        self.wait(max(0.0, d[2] - 0.95))

        alp = Text("Tail area = α (e.g. 5% two-sided)", font_size=26, color=ORANGE).to_edge(DOWN, buff=0.32)
        self.play(FadeIn(alp), run_time=0.75)
        self.wait(max(0.0, d[3] - 0.75))
        self.play(FadeOut(alp), run_time=0.5)

        stat = 2.25
        ds = Dot(axes.c2p(stat, f(stat)), color=YELLOW, radius=0.11)
        self.play(FadeIn(ds), run_time=0.55)
        self.wait(max(0.0, d[4] - 0.55))

        rej = Text("In red tail → reject H₀", font_size=28, color=RED).to_edge(DOWN, buff=0.32)
        self.play(FadeIn(rej), run_time=0.65)
        self.wait(max(0.0, d[5] - 0.65))

        ds2 = Dot(axes.c2p(0.4, f(0.4)), color=GREEN, radius=0.11)
        self.play(FadeOut(rej), ReplacementTransform(ds, ds2), run_time=0.7)
        self.wait(max(0.0, d[6] - 0.7))

        mid = Text("Central values → fail to reject", font_size=26, color=GREEN).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(mid), run_time=0.65)
        self.wait(max(0.0, d[7] - 0.65))
        self.play(FadeOut(mid), run_time=0.5)

        cv = MathTex(r"\pm z_{\alpha/2}", font_size=32, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cv), run_time=0.75)
        self.wait(max(0.0, d[8] - 0.5 - 0.75))
        self.play(FadeOut(cv), run_time=0.5)

        fin = Text("Reject = data unlikely under H₀, not proof of a specific alternative", font_size=22, color=TEAL).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(fin), run_time=0.9)
        self.wait(max(0.0, d[9] - 0.9))

        self.play(FadeOut(t0), FadeOut(axes), FadeOut(graph), FadeOut(left), FadeOut(right), FadeOut(ds2), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
