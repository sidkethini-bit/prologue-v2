from manim import *
import numpy as np


class LinearRegressionScene(Scene):
    D = [7.4, 6.8, 7.62, 7.78, 8.3, 8.07, 8.07, 8.38, 7.85, 9.35]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[0, 5, 1], y_range=[0, 6, 1],
            x_length=6.5, y_length=4.0,
            axis_config={"font_size": 22},
        ).shift(DOWN * 0.15)
        rng = np.random.default_rng(9)
        xs = np.array([0.6, 1.2, 1.8, 2.4, 3.0, 3.6, 4.2])
        ys = 1.1 * xs + 0.9 + rng.normal(0, 0.45, len(xs))
        dots = VGroup(*[Dot(axes.c2p(float(xs[i]), float(ys[i])), radius=0.09, color=BLUE) for i in range(len(xs))])
        x0, x1 = 0.4, 4.6
        line = Line(axes.c2p(x0, 1.1 * x0 + 0.9), axes.c2p(x1, 1.1 * x1 + 0.9), color=YELLOW, stroke_width=4)

        t0 = Text("Least-squares regression line", font_size=38, color=GOLD).to_edge(UP, buff=0.3)
        self.play(Write(t0), run_time=0.9)
        self.wait(max(0.0, d[0] - 0.9))

        self.play(Create(axes), FadeIn(dots), run_time=1.05)
        self.wait(max(0.0, d[1] - 1.05))

        goal = MathTex(r"y=\beta_0+\beta_1 x", font_size=34, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(goal), run_time=0.85)
        self.wait(max(0.0, d[2] - 0.85))
        self.play(FadeOut(goal), run_time=0.5)

        res = VGroup()
        for i in range(len(xs)):
            yhat = 1.1 * xs[i] + 0.9
            p0 = axes.c2p(float(xs[i]), float(ys[i]))
            p1 = axes.c2p(float(xs[i]), float(yhat))
            res.add(DashedLine(p0, p1, color=ORANGE, stroke_width=2))
        self.play(Create(line), run_time=0.9)
        self.wait(max(0.0, d[3] - 0.9))

        for r in res:
            self.play(Create(r), run_time=0.25)
        self.wait(max(0.0, d[4] - len(res) * 0.25))

        sq = Text("Square vertical gaps → emphasize big misses", font_size=24, color=ORANGE).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(sq), run_time=0.75)
        self.wait(max(0.0, d[5] - 0.75))
        self.play(FadeOut(sq), run_time=0.5)

        rot = Text("Tilting the line stretches or shrinks residuals", font_size=24, color=TEAL).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(rot), run_time=0.72)
        self.wait(max(0.0, d[6] - 0.72))
        self.play(FadeOut(rot), run_time=0.5)

        bal = MathTex(r"\text{Best }\hat\beta\text{ balances pulls from all points}", font_size=24, color=GREEN).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(bal), run_time=0.75)
        self.wait(max(0.0, d[7] - 0.75))
        self.play(FadeOut(bal), run_time=0.5)

        mse = Text("Small MSE ⇒ line tracks the trend", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(mse), run_time=0.68)
        self.wait(max(0.0, d[8] - 0.68))
        self.play(FadeOut(mse), run_time=0.5)

        fin = Text("Minimize Σ vertical squared errors — not horizontal", font_size=22, color=MAROON_B).to_edge(DOWN, buff=0.24)
        self.play(FadeIn(fin), run_time=0.85)
        self.wait(max(0.0, d[9] - 0.85))

        self.play(FadeOut(t0), FadeOut(axes), FadeOut(dots), FadeOut(line), FadeOut(res), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
