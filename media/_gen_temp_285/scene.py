from manim import *
import numpy as np


class EmpiricalRuleScene(Scene):
    D = [6.816, 6.528, 5.712, 6.624, 5.304, 7.176, 6.480, 6.888, 6.048, 7.632]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def phi(self, x):
        return (1.0 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * x * x)

    def region(self, ax, a, b, color):
        xs = np.linspace(a, b, 48)
        pts = [ax.c2p(a, 0)]
        for xv in xs:
            pts.append(ax.c2p(xv, self.phi(xv)))
        pts.append(ax.c2p(b, 0))
        return Polygon(*pts, color=color, fill_opacity=0.42, stroke_width=0)

    def construct(self):
        ax = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 0.45, 0.1],
            x_length=9,
            y_length=2.8,
            axis_config={"include_tip": True, "stroke_width": 2},
        ).shift(DOWN * 0.35)

        e = 0.0
        title = Text("Empirical rule (68–95–99.7)", font_size=36, color=GOLD).to_edge(UP, buff=0.22)
        self.play(Write(title), run_time=0.65)
        e += 0.65
        self.wseg(0, e)

        e = 0.0
        curve = ax.plot(self.phi, x_range=[-4, 4], color=WHITE, stroke_width=3)
        self.play(Create(ax), run_time=0.72)
        e += 0.72
        self.play(Create(curve), run_time=0.75)
        e += 0.75
        self.wseg(1, e)

        e = 0.0
        r68 = self.region(ax, -1, 1, BLUE)
        self.play(FadeIn(r68), run_time=0.75)
        e += 0.75
        self.wseg(2, e)

        e = 0.0
        lab68 = Text("≈ 68% within 1σ", font_size=28, color=BLUE).next_to(ax, DOWN, buff=0.35)
        self.play(Write(lab68), run_time=0.65)
        e += 0.65
        self.wseg(3, e)

        e = 0.0
        r95 = self.region(ax, -2, 2, GREEN)
        self.play(FadeOut(r68), FadeIn(r95), run_time=0.85)
        e += 0.85
        lab95 = Text("≈ 95% within 2σ", font_size=28, color=GREEN).move_to(lab68)
        self.play(Transform(lab68, lab95), run_time=0.65)
        e += 0.65
        self.wseg(4, e)

        e = 0.0
        cap = Text("Thin tails beyond 2σ", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.18)
        self.play(FadeIn(cap), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        self.play(FadeOut(cap), run_time=0.5)
        e += 0.5
        r99 = self.region(ax, -3, 3, MAROON)
        self.play(FadeOut(r95), FadeIn(r99), run_time=0.85)
        e += 0.85
        self.wseg(6, e)

        e = 0.0
        lab99 = Text("≈ 99.7% within 3σ", font_size=28, color=MAROON).move_to(lab68)
        self.play(Transform(lab68, lab99), run_time=0.65)
        e += 0.65
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(r99, scale_factor=1.03), run_time=0.65)
        e += 0.65
        self.wseg(8, e)

        e = 0.0
        fin = Text("σ-bands stack probability under the bell", font_size=26, color=WHITE).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(fin), run_time=0.65)
        e += 0.65
        self.play(Indicate(curve, scale_factor=1.02), run_time=0.65)
        e += 0.65
        self.wseg(9, e)
        self.wait(0.5)
