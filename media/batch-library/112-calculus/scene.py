from manim import *
import numpy as np


class ImplicitDifferentiationScene(Scene):
    D = [8.26, 7.06, 6.55, 6.31, 5.76, 5.88, 7.30, 5.50, 7.11, 6.99]

    def construct(self):
        d = self.D
        sil = 0.55

        # seg 0
        t0 = Text("Implicit differentiation", font_size=40, color=GOLD).to_edge(UP, buff=0.35)
        s0 = Text("Equations tying x and y together", font_size=28, color=WHITE).next_to(t0, DOWN, buff=0.25)
        self.play(Write(t0), run_time=0.85)
        self.play(FadeIn(s0), run_time=0.85)
        self.wait(max(0.05, d[0] - 1.7 - sil))
        self.play(FadeOut(t0), FadeOut(s0), run_time=sil)

        axes = Axes(
            x_range=[-2.2, 2.2, 1],
            y_range=[-2.2, 2.2, 1],
            x_length=5.8,
            y_length=5.8,
            axis_config={"include_numbers": True, "font_size": 20},
        ).scale(0.72).shift(DOWN * 0.15)
        al = axes.get_axis_labels(x_label="x", y_label="y")

        R = 1.35
        circle = ParametricFunction(
            lambda t: axes.c2p(R * np.cos(t), R * np.sin(t)),
            t_range=[0, TAU],
            color=BLUE,
            stroke_width=3,
        )
        eq = MathTex(r"x^2 + y^2 = R^2", font_size=36, color=WHITE).to_edge(UP, buff=0.25)

        # seg 1
        cap1 = Text("Circle from a single equation", font_size=28, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Create(axes), Write(al), Write(eq), Write(cap1), run_time=1.8)
        self.play(Create(circle), run_time=1.2)
        self.wait(max(0.05, d[1] - 3.0 - sil))
        self.play(FadeOut(cap1), run_time=sil)

        # seg 2 tracing
        pt = Dot(axes.c2p(R * 0.7, R * np.sqrt(1 - 0.49)), color=GREEN, radius=0.09)
        cap2 = Text("Moving on the curve changes both x and y", font_size=26, color=GREEN).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(pt), Write(cap2), run_time=1.1)
        for ang in [0.9, 1.7, 2.6, 3.6, 4.8]:
            self.play(pt.animate.move_to(axes.c2p(R * np.cos(ang), R * np.sin(ang))), run_time=0.52)
        self.wait(max(0.05, d[2] - 1.1 - 5 * 0.52 - sil))
        self.play(FadeOut(cap2), run_time=sil)

        # seg 3 differentiate both sides
        cap3 = Text("Differentiate each side with respect to x", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.28)
        self.play(Write(cap3), run_time=1.1)
        self.wait(max(0.05, d[3] - 1.1 - sil))
        self.play(FadeOut(cap3), run_time=sil)

        # seg 4 chain on y
        cap4 = Text("Every y adds a dy over dx factor", font_size=28, color=TEAL).to_edge(DOWN, buff=0.3)
        step1 = MathTex(r"2x + 2y\frac{dy}{dx} = 0", font_size=36, color=TEAL).move_to(UP * 2.35)
        self.play(Write(cap4), Write(step1), run_time=1.6)
        self.wait(max(0.05, d[4] - 1.6 - sil))
        self.play(FadeOut(cap4), run_time=sil)

        # seg 5 solve
        cap5 = Text("Solve for the slope dy over dx", font_size=28, color=GOLD).to_edge(DOWN, buff=0.3)
        step2 = MathTex(r"\frac{dy}{dx} = -\frac{x}{y}", font_size=40, color=GOLD).move_to(UP * 2.35)
        self.play(Write(cap5), ReplacementTransform(step1, step2), run_time=1.5)
        self.wait(max(0.05, d[5] - 1.5 - sil))
        self.play(FadeOut(cap5), run_time=sil)

        # seg 6 depends on point
        cap6 = Text("Slope uses both coordinates at the point", font_size=26, color=WHITE).to_edge(DOWN, buff=0.28)
        self.play(Write(cap6), Indicate(pt, scale_factor=1.2), run_time=1.3)
        self.wait(max(0.05, d[6] - 1.3 - sil))
        self.play(FadeOut(cap6), run_time=sil)

        # seg 7 vertical tangent
        cap7 = Text("Where y is zero, slope may blow up", font_size=26, color=RED).to_edge(DOWN, buff=0.28)
        self.play(Write(cap7), run_time=1.1)
        self.wait(max(0.05, d[7] - 1.1 - sil))
        self.play(FadeOut(cap7), run_time=sil)

        # seg 8 other curves
        cap8 = Text("Same idea for ellipses and other implicit curves", font_size=24, color=BLUE).to_edge(DOWN, buff=0.25)
        self.play(Write(cap8), run_time=1.2)
        self.wait(max(0.05, d[8] - 1.2 - sil))
        self.play(FadeOut(cap8), run_time=sil)

        # seg 9
        fin = Text("Paired motion on the constraint is the picture", font_size=28, color=GOLD).move_to(UP * 2.5)
        self.play(Write(fin), run_time=1.1)
        self.wait(max(0.05, d[9] - 1.1 - 1.0 - 0.5))
        self.play(
            FadeOut(fin),
            FadeOut(eq),
            FadeOut(step2),
            FadeOut(axes),
            FadeOut(al),
            FadeOut(circle),
            FadeOut(pt),
            run_time=1.0,
        )
        self.wait(0.5)
