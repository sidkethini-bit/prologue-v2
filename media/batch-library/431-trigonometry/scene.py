from manim import *
import numpy as np


class SimpleHarmonicMotionScene(Scene):
    D = [7.12, 7.35, 8.25, 7.2, 6.9, 9.15, 7.65, 6.97, 7.57, 6.75]

    def construct(self):
        d = self.D
        pivot = LEFT * 3.5 + UP * 0.8
        L = 2.0
        theta0 = PI / 5

        title = Text("Simple harmonic motion", font_size=40, color=BLUE).to_edge(UP)
        self.play(Write(title), run_time=0.5)
        self.wait(d[0] - 0.5)

        self.play(title.animate.scale(0.55).to_edge(UP), run_time=0.5)
        rod0 = Line(pivot, pivot + L * (np.sin(theta0) * RIGHT + -np.cos(theta0) * UP), color=WHITE, stroke_width=4)
        bob0 = Dot(rod0.get_end(), radius=0.12, color=YELLOW)
        pivot_dot = Dot(pivot, radius=0.08, color=GRAY)
        pend = VGroup(pivot_dot, rod0, bob0)
        self.play(Create(pivot_dot), Create(rod0), FadeIn(bob0), run_time=0.5)
        self.wait(d[1] - 0.5)

        rod1 = Line(pivot, pivot + L * (np.sin(-theta0) * RIGHT + -np.cos(-theta0) * UP), color=WHITE, stroke_width=4)
        bob1 = Dot(rod1.get_end(), radius=0.12, color=YELLOW)
        self.play(Transform(rod0, rod1), Transform(bob0, bob1), run_time=0.5)
        self.wait(d[2] - 0.5)

        arc_sw = Arc(radius=0.55, start_angle=-PI / 2 - theta0, angle=2 * theta0, arc_center=pivot, color=TEAL, stroke_width=2)
        self.play(Create(arc_sw), run_time=0.5)
        self.wait(d[3] - 0.5)

        bob = bob0.get_center()
        h_proj = np.array([bob[0], pivot[1], 0.0])
        proj_line = DashedLine(bob, h_proj, color=ORANGE, stroke_width=2)
        proj_dot = Dot(h_proj, radius=0.1, color=ORANGE)
        self.play(Create(proj_line), FadeIn(proj_dot), run_time=0.5)
        self.wait(d[4] - 0.5)

        ax = Axes(
            x_range=[0, 6.5, PI / 2],
            y_range=[-1.35, 1.35, 0.5],
            x_length=6.5,
            y_length=2.8,
        ).shift(RIGHT * 3.0 + DOWN * 0.35)
        graph = ax.plot(lambda t: 1.1 * np.sin(t), color=YELLOW, x_range=[0, 6.3], stroke_width=3)
        self.play(Create(ax), run_time=0.5)
        self.play(Create(graph), run_time=0.5)
        self.wait(d[5] - 1.0)

        self.play(FadeOut(arc_sw), FadeOut(proj_line), FadeOut(proj_dot), run_time=0.5)
        spring_top = RIGHT * 0.8 + UP * 1.2
        spring_bot = spring_top + DOWN * 1.5
        spring = Line(spring_top, spring_bot, color=GRAY, stroke_width=2)
        mass = Rectangle(width=0.55, height=0.35, color=GREEN, fill_opacity=0.35, stroke_width=2).next_to(spring_bot, DOWN, buff=0.05)
        self.play(Create(spring), FadeIn(mass), run_time=0.5)
        self.play(mass.animate.shift(DOWN * 0.2), run_time=0.5)
        self.wait(d[6] - 1.0)

        self.play(FadeOut(spring), FadeOut(mass), run_time=0.5)
        lin = Text("Linear restoring force \u2192 sinusoidal motion", font_size=24).to_edge(DOWN)
        self.play(FadeIn(lin), run_time=0.5)
        self.wait(d[7] - 0.5)

        self.play(FadeOut(lin), run_time=0.5)
        amp = Text("Amplitude matches peak displacement; period matches one full cycle", font_size=22).to_edge(DOWN)
        self.play(FadeIn(amp), run_time=0.5)
        self.wait(d[8] - 0.5)

        self.play(FadeOut(amp), run_time=0.5)
        phys = Text("Oscillations, sound, and AC signals share this sine language", font_size=24).to_edge(DOWN)
        self.play(FadeIn(phys), run_time=0.5)
        self.wait(d[9] - 2.0)

        self.play(
            FadeOut(title),
            FadeOut(pend),
            FadeOut(ax),
            FadeOut(graph),
            FadeOut(phys),
            run_time=0.5,
        )
        self.wait(0.5)
