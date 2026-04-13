from manim import *
import numpy as np


class NormalFromDataScene(Scene):
    D = [8.38, 7.85, 7.33, 7.92, 8.22, 7.4, 7.55, 7.48, 6.73, 8.38]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[-3, 3, 1], y_range=[0, 0.55, 0.1],
            x_length=8.0, y_length=3.0,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.35)
        rng = np.random.default_rng(11)
        spread = [axes.c2p(float(rng.uniform(-2.5, 2.5)), 0.06, 0) for _ in range(28)]
        tight = [axes.c2p(float(rng.normal(0, 0.5)), 0.06, 0) for _ in range(28)]
        dots = VGroup(*[Dot(p, radius=0.055, color=BLUE) for p in spread])
        dots2 = VGroup(*[Dot(p, radius=0.055, color=BLUE) for p in tight])

        t0 = Text("Data cloud → normal curve", font_size=40, color=BLUE).to_edge(UP, buff=0.32)
        self.play(Write(t0), run_time=0.9)
        self.play(Create(axes), FadeIn(dots), run_time=1.15)
        self.wait(max(0.0, d[0] - 0.9 - 1.15))

        self.play(Indicate(dots, scale_factor=1.06), run_time=0.9)
        self.wait(max(0.0, d[1] - 0.9))

        t2 = Text("A central pile hints where the mean lives", font_size=26, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(t2), run_time=0.8)
        self.wait(max(0.0, d[2] - 0.8))
        self.play(FadeOut(t2), run_time=0.5)

        mu, sig = 0.0, 1.0
        nd = lambda x: np.exp(-0.5 * ((x - mu) / sig) ** 2) / (sig * np.sqrt(2 * np.pi))
        curve = axes.plot(nd, x_range=[-3, 3], color=YELLOW)
        self.play(Create(curve), run_time=1.05)
        self.wait(max(0.0, d[3] - 1.05))

        sym = MathTex(r"\text{symmetric around }\mu", font_size=30, color=GREEN).to_edge(DOWN, buff=0.32)
        self.play(Write(sym), run_time=0.9)
        self.wait(max(0.0, d[4] - 0.9))
        self.play(FadeOut(sym), run_time=0.5)

        mline = DashedLine(axes.c2p(mu, 0), axes.c2p(mu, nd(mu)), color=RED)
        ml = MathTex(r"\mu", font_size=36, color=RED).next_to(mline, UP, buff=0.08)
        self.play(Create(mline), FadeIn(ml), run_time=0.85)
        self.wait(max(0.0, d[5] - 0.85))

        tail = Text("Tails fall off: extremes are uncommon", font_size=26, color=ORANGE).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(tail), run_time=0.75)
        self.wait(max(0.0, d[6] - 0.75))
        self.play(FadeOut(tail), run_time=0.5)

        self.play(ReplacementTransform(dots, dots2), run_time=1.05)
        self.wait(max(0.0, d[7] - 1.05))

        link = Text("Dense center aligns with the curve’s peak", font_size=24, color=TEAL).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(link), run_time=0.8)
        self.wait(max(0.0, d[8] - 0.8))
        self.play(FadeOut(link), run_time=0.5)

        fin = Text("Many small effects → Gaussian bell in the limit", font_size=24, color=GOLD).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(fin), run_time=0.85)
        self.wait(max(0.0, d[9] - 0.85))

        self.play(
            FadeOut(t0), FadeOut(dots2), FadeOut(axes), FadeOut(curve), FadeOut(mline), FadeOut(ml), FadeOut(fin),
            run_time=0.5,
        )
        self.wait(0.5)
