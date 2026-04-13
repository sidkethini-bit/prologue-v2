from manim import *
import numpy as np


class SDvsStandardErrorScene(Scene):
    D = [6.168, 5.712, 6.000, 6.120, 6.792, 6.720, 6.624, 5.952, 5.808, 6.480]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def gauss(self, x, mu, sig):
        return (1.0 / (sig * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu) / sig) ** 2)

    def construct(self):
        axl = Axes(
            x_range=[-5, 5, 1],
            y_range=[0, 0.5, 0.1],
            x_length=4.2,
            y_length=2.4,
            axis_config={"include_tip": True, "stroke_width": 2},
        ).shift(LEFT * 2.35 + DOWN * 0.1)
        axr = Axes(
            x_range=[-2, 2, 0.5],
            y_range=[0, 1.4, 0.3],
            x_length=4.2,
            y_length=2.4,
            axis_config={"include_tip": True, "stroke_width": 2},
        ).shift(RIGHT * 2.35 + DOWN * 0.1)

        pop = axl.plot(lambda x: self.gauss(x, 0, 1.6), x_range=[-5, 5], color=BLUE, stroke_width=3)
        se_curve = axr.plot(lambda x: self.gauss(x, 0, 0.45), x_range=[-2, 2], color=GREEN, stroke_width=3)

        e = 0.0
        title = Text("Standard deviation vs standard error", font_size=32, color=GOLD).to_edge(UP, buff=0.15)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        self.play(Create(axl), Create(pop), run_time=0.75)
        e += 0.75
        t1 = Text("Population σ: spread of individuals", font_size=24, color=BLUE).next_to(axl, DOWN, buff=0.35)
        self.play(Write(t1), run_time=0.55)
        e += 0.55
        self.wseg(1, e)

        e = 0.0
        self.play(Create(axr), Create(se_curve), run_time=0.75)
        e += 0.75
        t2 = Text("Standard error: spread of sample means", font_size=24, color=GREEN).next_to(axr, DOWN, buff=0.35)
        self.play(Write(t2), run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        self.play(Indicate(pop, scale_factor=1.02), Indicate(se_curve, scale_factor=1.02), run_time=0.65)
        e += 0.65
        self.wseg(3, e)

        e = 0.0
        means = VGroup()
        rng = np.random.default_rng(1)
        for _ in range(18):
            m = rng.normal(0, 0.45)
            means.add(Dot(axr.c2p(m, 0.05), color=YELLOW, radius=0.06))
        self.play(*[FadeIn(d) for d in means], run_time=0.85)
        e += 0.85
        self.wseg(4, e)

        e = 0.0
        form = MathTex(r"\text{SE} \approx \sigma / \sqrt{n}", font_size=30).to_edge(DOWN, buff=0.25)
        self.play(Write(form), run_time=0.6)
        e += 0.6
        self.wseg(5, e)

        e = 0.0
        n3 = Text("Means vary less than raw data", font_size=24, color=WHITE).to_edge(DOWN, buff=0.15)
        self.play(FadeOut(form), FadeIn(n3), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        n4 = Text("Error bars on averages use SE, not σ", font_size=24, color=YELLOW).move_to(n3)
        self.play(Transform(n3, n4), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        n5 = Text("Do not confuse individual spread with mean precision", font_size=24, color=RED).move_to(n3)
        self.play(Transform(n3, n5), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("σ for people, SE for averages", font_size=28, color=GOLD).move_to(n3)
        self.play(Transform(n3, fin), run_time=0.55)
        e += 0.55
        self.play(Indicate(VGroup(pop, se_curve), scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(9, e)
        self.wait(0.5)
