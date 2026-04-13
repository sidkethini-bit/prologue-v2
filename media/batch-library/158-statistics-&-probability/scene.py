from manim import *
import math
import numpy as np


class PdfCdfScene(Scene):
    D = [7.78, 7.17, 7.55, 6.35, 6.28, 5.6, 6.88, 6.95, 7.17, 6.8]

    def construct(self):
        d = self.D
        a1 = Axes(
            x_range=[-4, 4, 1], y_range=[0, 0.55, 0.1],
            x_length=8.0, y_length=1.8,
            axis_config={"font_size": 20},
        ).shift(UP * 1.05)
        a2 = Axes(
            x_range=[-4, 4, 1], y_range=[0, 1.1, 0.2],
            x_length=8.0, y_length=1.8,
            axis_config={"font_size": 20},
        ).shift(DOWN * 1.05)
        mu, sig = 0.0, 1.0
        pdf = lambda x: np.exp(-0.5 * ((x - mu) / sig) ** 2) / (sig * np.sqrt(2 * np.pi))
        g1 = a1.plot(pdf, x_range=[-4, 4], color=BLUE)
        cdf = lambda x: 0.5 * (1 + math.erf((x - mu) / (sig * math.sqrt(2))))
        g2 = a2.plot(cdf, x_range=[-4, 4], color=YELLOW)

        t0 = Text("From PDF f(x) to CDF F(x)", font_size=38, color=GOLD).to_edge(UP, buff=0.15)
        self.play(Write(t0), run_time=0.9)
        self.wait(max(0.0, d[0] - 0.9))

        self.play(Create(a1), Create(g1), run_time=1.0)
        self.wait(max(0.0, d[1] - 1.0))

        pos = Text("Density is nonnegative; total area under f is one", font_size=24, color=TEAL).to_edge(DOWN, buff=0.12)
        self.play(FadeIn(pos), run_time=0.75)
        self.wait(max(0.0, d[2] - 0.75))
        self.play(FadeOut(pos), run_time=0.5)

        self.play(Create(a2), run_time=0.85)
        self.wait(max(0.0, d[3] - 0.85))

        self.play(Create(g2), run_time=1.0)
        self.wait(max(0.0, d[4] - 1.0))

        acc = MathTex(r"F(x)=\int_{-\infty}^x f(t)\,dt", font_size=28, color=GREEN).to_edge(DOWN, buff=0.2)
        self.play(Write(acc), run_time=0.95)
        self.wait(max(0.0, d[5] - 0.95))
        self.play(FadeOut(acc), run_time=0.5)

        mono = Text("F is nondecreasing as we sweep probability from left to right", font_size=22, color=ORANGE).to_edge(DOWN, buff=0.14)
        self.play(FadeIn(mono), run_time=0.78)
        self.wait(max(0.0, d[6] - 0.78))
        self.play(FadeOut(mono), run_time=0.5)

        steep = Text("Where f is tall, F rises steeply", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.18)
        self.play(FadeIn(steep), run_time=0.68)
        self.wait(max(0.0, d[7] - 0.68))
        self.play(FadeOut(steep), run_time=0.5)

        flat = Text("Where f is near zero, F barely moves", font_size=26, color=WHITE).to_edge(DOWN, buff=0.18)
        self.play(FadeIn(flat), run_time=0.68)
        self.wait(max(0.0, d[8] - 0.68))
        self.play(FadeOut(flat), run_time=0.5)

        lim = Text("As x→∞, F(x)→1: all mass collected", font_size=26, color=MAROON_B).to_edge(DOWN, buff=0.18)
        self.play(FadeIn(lim), run_time=0.72)
        self.wait(max(0.0, d[9] - 0.72))

        self.play(FadeOut(t0), FadeOut(a1), FadeOut(a2), FadeOut(g1), FadeOut(g2), FadeOut(lim), run_time=0.5)
        self.wait(0.5)
