from manim import *
import numpy as np


class ProductSumWavesScene(Scene):
    D = [6.9, 7.05, 5.55, 7.27, 9.38, 7.5, 9.0, 8.78, 7.5, 7.42]

    def construct(self):
        d = self.D
        ax = Axes(
            x_range=[0, 6.5, PI],
            y_range=[-2.6, 2.6, 1],
            x_length=9,
            y_length=3.6,
            axis_config={"include_tip": True, "stroke_width": 2},
        ).shift(DOWN * 0.35)

        t0 = Text("Product-to-sum and sum-to-product", font_size=32, color=BLUE).to_edge(UP)
        self.play(Write(t0), run_time=0.5)
        self.wait(d[0] - 0.5)

        self.play(t0.animate.scale(0.72).to_edge(UP), run_time=0.5)
        sub = Text("Sums and products swap roles", font_size=28).next_to(t0, DOWN, buff=0.12)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(d[1] - 1.0)

        self.play(FadeOut(sub), run_time=0.5)
        self.play(Create(ax), run_time=0.5)
        self.wait(d[2] - 1.0)

        g1 = ax.plot(lambda x: np.sin(x), color=BLUE, x_range=[0, 6.3], stroke_width=3)
        g2 = ax.plot(lambda x: 0.9 * np.sin(2.2 * x), color=RED, x_range=[0, 6.3], stroke_width=3)
        self.play(Create(g1), run_time=0.5)
        self.play(Create(g2), run_time=0.5)
        self.wait(d[3] - 1.0)

        gsum = ax.plot(lambda x: np.sin(x) + 0.9 * np.sin(2.2 * x), color=GREEN, x_range=[0, 6.3], stroke_width=3)
        self.play(Create(gsum), run_time=0.5)
        lab = MathTex(r"\sin\alpha+\sin\beta \leftrightarrow 2\sin\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}", font_size=22).to_edge(DOWN)
        self.play(FadeIn(lab), run_time=0.5)
        self.wait(d[4] - 1.0)

        self.play(Indicate(gsum, scale_factor=1.02), run_time=0.5)
        self.wait(d[5] - 0.5)

        self.play(FadeOut(lab), run_time=0.5)
        lab2 = MathTex(r"\cos\alpha+\cos\beta = 2\cos\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}", font_size=24).to_edge(DOWN)
        self.play(FadeIn(lab2), run_time=0.5)
        self.wait(d[6] - 0.5)

        self.play(FadeOut(lab2), run_time=0.5)
        lab3 = MathTex(
            r"\sin\alpha\cos\beta=\tfrac12\big(\sin(\alpha+\beta)+\sin(\alpha-\beta)\big)",
            font_size=24,
        ).to_edge(DOWN)
        self.play(FadeIn(lab3), run_time=0.5)
        self.wait(d[7] - 0.5)

        self.play(FadeOut(lab3), run_time=0.5)
        phys = Text("Beats and interference share this algebra", font_size=26).to_edge(DOWN)
        self.play(FadeIn(phys), run_time=0.5)
        self.wait(d[8] - 0.5)

        self.play(FadeOut(phys), run_time=0.5)
        fin = Text("Two waves pointwise-sum to one combined graph", font_size=26, color=YELLOW).to_edge(DOWN)
        self.play(FadeIn(fin), run_time=0.5)
        self.wait(d[9] - 2.0)

        self.play(FadeOut(t0), FadeOut(ax), FadeOut(g1), FadeOut(g2), FadeOut(gsum), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
