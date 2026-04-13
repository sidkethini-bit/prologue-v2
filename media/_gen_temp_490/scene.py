from manim import *
import numpy as np


class CorrelationDynamicScatterScene(Scene):
    D = [5.760, 6.552, 5.640, 5.760, 7.056, 6.384, 6.288, 6.096, 6.912, 5.448]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        ax = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 5, 1],
            x_length=5.5,
            y_length=5,
            axis_config={"include_tip": False, "stroke_width": 2},
        ).shift(DOWN * 0.15)

        rng = np.random.default_rng(3)
        xs = np.array([0.6, 1.4, 2.1, 2.9, 3.5, 4.2])

        def pts_from_noise(scale):
            base = 0.4 + 0.95 * xs
            return [ax.c2p(xs[i], base[i] + scale * rng.normal()) for i in range(len(xs))]

        p0 = pts_from_noise(0.0)
        dots = VGroup(*[Dot(p0[i], color=BLUE, radius=0.1) for i in range(len(xs))])
        fit = Line(ax.c2p(0.4, 0.78), ax.c2p(4.6, 4.77), color=YELLOW, stroke_width=3)
        rlab = MathTex(r"r \approx 1", font_size=36, color=GOLD).to_corner(UR, buff=0.35)

        e = 0.0
        title = Text("Correlation as scatter tightness", font_size=32, color=GOLD).to_edge(UP, buff=0.15)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        self.play(Create(ax), FadeIn(dots), Create(fit), Write(rlab), run_time=0.85)
        e += 0.85
        self.wseg(1, e)

        e = 0.0
        p1 = pts_from_noise(0.25)
        self.play(*[dots[i].animate.move_to(p1[i]) for i in range(len(xs))], run_time=0.65)
        e += 0.65
        r2 = MathTex(r"r \approx 0.85", font_size=36, color=GOLD).move_to(rlab)
        self.play(Transform(rlab, r2), run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        p2 = pts_from_noise(0.55)
        self.play(*[dots[i].animate.move_to(p2[i]) for i in range(len(xs))], run_time=0.55)
        e += 0.55
        self.wseg(3, e)

        e = 0.0
        p3 = [ax.c2p(xs[i], 4.2 - 0.85 * xs[i] + 0.4 * rng.normal()) for i in range(len(xs))]
        self.play(*[dots[i].animate.move_to(p3[i]) for i in range(len(xs))], run_time=0.65)
        e += 0.65
        fit2 = Line(ax.c2p(0.5, 4.0), ax.c2p(4.5, 0.5), color=YELLOW, stroke_width=3)
        self.play(Transform(fit, fit2), run_time=0.55)
        e += 0.55
        r3 = MathTex(r"r \approx -0.9", font_size=36, color=GOLD).move_to(rlab)
        self.play(Transform(rlab, r3), run_time=0.5)
        e += 0.5
        self.wseg(4, e)

        e = 0.0
        p4 = [ax.c2p(rng.uniform(0.4, 4.6), rng.uniform(0.4, 4.6)) for _ in range(len(xs))]
        self.play(*[dots[i].animate.move_to(p4[i]) for i in range(len(xs))], run_time=0.75)
        e += 0.75
        r4 = MathTex(r"r \approx 0", font_size=36, color=GOLD).move_to(rlab)
        self.play(FadeOut(fit), Transform(rlab, r4), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        cap = Text("Outliers can lever r; always plot data", font_size=24, color=WHITE).to_edge(DOWN, buff=0.2)
        self.play(Write(cap), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        cap2 = MathTex(r"r^2 \text{ : variance explained (linear)}", font_size=26).to_edge(DOWN, buff=0.25)
        self.play(ReplacementTransform(cap, cap2), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        cap3 = Text("Correlation does not imply causation", font_size=24, color=RED).to_edge(DOWN, buff=0.2)
        self.play(ReplacementTransform(cap2, cap3), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("r summarizes straight-line association", font_size=28, color=GOLD).move_to(cap3)
        self.play(ReplacementTransform(cap3, fin), run_time=0.5)
        e += 0.5
        self.play(Indicate(dots, scale_factor=1.08), run_time=0.5)
        e += 0.5
        self.wseg(9, e)
        self.wait(0.5)
