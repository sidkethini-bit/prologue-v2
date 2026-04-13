from manim import *
import numpy as np


class RadiansDegreesSyncedScene(Scene):
    D = [8.064, 7.176, 8.688, 6.648, 8.160, 6.720, 7.896, 7.704, 8.664, 7.344]

    def construct(self):
        d = self.D
        S = 0.55

        # seg 0
        title = Text("Radians versus degrees", font_size=40, color=GOLD).to_edge(UP, buff=0.35)
        sub = Text("Two languages for the same rotation", font_size=26, color=WHITE)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(Write(title), run_time=2.0)
        self.play(FadeIn(sub), run_time=1.4)
        self.wait(d[0] - 3.4)
        self.play(FadeOut(title), FadeOut(sub), run_time=S)

        axes = Axes(
            x_range=[-1.4, 1.4, 0.5],
            y_range=[-1.4, 1.4, 0.5],
            x_length=5.5,
            y_length=5.5,
            axis_config={"include_numbers": False, "tip_width": 0.14, "tip_height": 0.14},
        ).shift(LEFT * 0.85)
        circ = Circle(radius=2.2, color=WHITE, stroke_width=2.5).move_to(axes.c2p(0, 0))
        O = np.array(axes.c2p(0, 0))

        # seg 1
        cap1 = Text("On a unit circle, radians equal arc length cut off", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(Create(axes), Create(circ), run_time=2.2)
        arc = Arc(radius=0.55, start_angle=0, angle=PI / 3, arc_center=O, color=GREEN, stroke_width=4)
        self.play(Create(arc), run_time=1.0)
        self.play(Write(cap1), run_time=1.3)
        self.wait(d[1] - 4.5)
        self.play(FadeOut(cap1), run_time=S)

        # seg 2 — 90°
        cap2 = Text("Quarter turn: 90° = π/2 radians", font_size=26, color=WHITE).to_edge(DOWN, buff=0.35)
        arc90 = Arc(radius=0.55, start_angle=0, angle=PI / 2, arc_center=O, color=GREEN, stroke_width=4)
        self.play(Transform(arc, arc90), run_time=1.3)
        self.play(Write(cap2), run_time=1.2)
        self.wait(d[2] - 2.5)
        self.play(FadeOut(cap2), run_time=S)

        # seg 3 — 180°
        cap3 = Text("Half turn: 180° = π radians", font_size=26, color=WHITE).to_edge(DOWN, buff=0.35)
        arc180 = Arc(radius=0.55, start_angle=0, angle=PI, arc_center=O, color=GREEN, stroke_width=4)
        self.play(Transform(arc, arc180), run_time=1.1)
        self.play(Write(cap3), run_time=1.1)
        self.wait(d[3] - 2.2)
        self.play(FadeOut(cap3), run_time=S)

        # seg 4 — full 2π
        cap4 = Text("Full turn: 360° = 2π radians", font_size=28, color=GOLD).to_edge(DOWN, buff=0.35)
        ring = Circle(radius=0.52, color=GREEN, stroke_width=4).move_to(O)
        self.play(Transform(arc, ring), run_time=1.2)
        self.play(Write(cap4), run_time=1.5)
        self.wait(d[4] - 2.7)
        self.play(FadeOut(cap4), run_time=S)

        # seg 5 — degree ticks
        cap5 = Text("Degrees split the circle into 360 equal parts", font_size=24, color=BLUE).to_edge(DOWN, buff=0.35)
        self.play(FadeOut(arc), run_time=0.35)
        spokes = VGroup(
            *[
                Line(O, O + 2.25 * np.array([np.cos(np.radians(k)), np.sin(np.radians(k)), 0]), color=GRAY_B, stroke_width=1.2)
                for k in range(0, 360, 45)
            ]
        )
        self.play(Create(spokes), run_time=1.5)
        self.play(Write(cap5), run_time=1.2)
        self.wait(d[5] - 0.35 - 1.5 - 1.2)
        self.play(FadeOut(cap5), run_time=S)

        # seg 6
        cap6 = Text("Calculus prefers radians — clean derivatives for sine and cosine", font_size=22, color=RED).to_edge(DOWN, buff=0.32)
        self.play(Write(cap6), run_time=1.9)
        self.wait(d[6] - 1.9)
        self.play(FadeOut(cap6), run_time=S)

        # seg 7
        cap7 = Text("Arc length scales with radius; radians are defined on radius 1", font_size=22, color=WHITE).to_edge(DOWN, buff=0.32)
        self.play(Write(cap7), run_time=2.0)
        self.wait(d[7] - 2.0)
        self.play(FadeOut(cap7), run_time=S)

        # seg 8
        self.play(FadeOut(spokes), run_time=0.4)
        conv = VGroup(
            MathTex(r"\text{rad} = \deg \times \frac{\pi}{180}", font_size=32),
            MathTex(r"\deg = \text{rad} \times \frac{180}{\pi}", font_size=32),
        ).arrange(DOWN, buff=0.55).move_to(RIGHT * 2.35 + UP * 0.15)
        cap8 = Text("Convert either way with these factors", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(Write(conv), run_time=2.0)
        self.play(Write(cap8), run_time=1.2)
        self.wait(d[8] - 3.2)
        self.play(FadeOut(cap8), run_time=S)

        # seg 9
        self.play(FadeOut(conv), run_time=0.35)
        recap = Text("Radians = arc length on the unit circle", font_size=30, color=GOLD).move_to(UP * 0.1)
        self.play(Write(recap), run_time=1.45)
        self.wait(d[9] - 0.35 - 1.45 - 0.75)
        self.play(FadeOut(recap), FadeOut(axes), FadeOut(circ), run_time=0.75)
