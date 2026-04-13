from manim import *
import numpy as np


class MotionRateScene(Scene):
    D = [6.264, 6.984, 5.592, 5.256, 6.672, 6.36, 5.832, 6.096]

    def construct(self):
        d = self.D
        sil = 0.55

        def s(t):
            return 0.08 * t**2 + 0.15 * t

        def v_inst(t):
            return 0.16 * t + 0.15

        # seg 0 — car / position
        car = Text("Position s(t)", font_size=40, color=GOLD).to_edge(UP, buff=0.35)
        road = Line(LEFT * 4.5, RIGHT * 4.5, color=GRAY).shift(DOWN * 1.8)
        dot = Dot(road.get_start() + RIGHT * 0.5, color=BLUE, radius=0.12)
        cap = Text("A car’s location depends on time", font_size=26, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(car), Create(road), FadeIn(dot), Write(cap), run_time=2.0)
        self.play(dot.animate.shift(RIGHT * 5.5), run_time=1.8)
        self.wait(max(0.05, d[0] - 3.8))
        self.play(FadeOut(car), FadeOut(cap), FadeOut(road), FadeOut(dot), run_time=sil)

        # seg 1 — average over long window
        axes = Axes(
            x_range=[0, 8, 2],
            y_range=[0, 8, 2],
            x_length=6.2,
            y_length=3.6,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(UP * 0.15)
        axl = axes.get_axis_labels(x_label="t", y_label="s")
        g = axes.plot(s, x_range=[0.05, 7.5], color=BLUE, stroke_width=3)
        t0, t1 = 0.5, 6.5
        p0, p1 = axes.c2p(t0, s(t0)), axes.c2p(t1, s(t1))
        sec = Line(p0, p1, color=YELLOW, stroke_width=3)
        cap2 = Text("Average rate = Δs / Δt over a long window", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.3)
        self.play(Create(axes), Write(axl), run_time=1.2)
        self.play(Create(g), run_time=1.0)
        self.play(Create(sec), Write(cap2), run_time=1.4)
        self.wait(max(0.05, d[1] - 3.6))
        self.play(FadeOut(cap2), run_time=sil)

        # seg 2 — shorter window
        cap3 = Text("A shorter interval can give a different average", font_size=24, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap3), run_time=1.0)
        t1b = 4.2
        p1b = axes.c2p(t1b, s(t1b))
        sec2 = Line(p0, p1b, color=ORANGE, stroke_width=3)
        self.play(Transform(sec, sec2), run_time=1.0)
        self.wait(max(0.05, d[2] - 2.0))
        self.play(FadeOut(cap3), run_time=sil)

        # seg 3 — shrink interval
        cap4 = Text("Shrink the time window…", font_size=26, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap4), run_time=0.9)
        for te in [3.2, 2.4, 1.8]:
            pn = axes.c2p(te, s(te))
            self.play(Transform(sec, Line(p0, pn, color=ORANGE, stroke_width=3)), run_time=0.65)
        self.wait(max(0.05, d[3] - 0.9 - 3 * 0.65))
        self.play(FadeOut(cap4), run_time=sil)

        # seg 4 — limit
        cap5 = Text("As Δt → 0, average rate approaches one value", font_size=24, color=GREEN).to_edge(DOWN, buff=0.3)
        self.play(Write(cap5), run_time=1.1)
        ta = 1.2
        slope = v_inst(ta)
        b = s(ta) - slope * ta
        xs = np.linspace(0.2, 7.2, 60)
        tan_pts = [axes.c2p(x, slope * x + b) for x in xs]
        tang = VMobject(color=GREEN, stroke_width=3)
        tang.set_points_as_corners(tan_pts)
        self.play(ReplacementTransform(sec, tang), run_time=1.3)
        self.wait(max(0.05, d[4] - 2.4))
        self.play(FadeOut(cap5), run_time=sil)

        # seg 5 — instantaneous speed
        cap6 = Text("That limit is instantaneous speed", font_size=28, color=GOLD).to_edge(DOWN, buff=0.3)
        self.play(Write(cap6), run_time=1.2)
        self.wait(max(0.05, d[5] - 1.2))
        self.play(FadeOut(cap6), run_time=sil)

        # seg 6 — tangent on s–t graph
        cap7 = Text("On s versus t, it’s the tangent slope", font_size=26, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap7), run_time=1.1)
        self.wait(max(0.05, d[6] - 1.1))
        self.play(FadeOut(cap7), run_time=sil)

        # seg 7 — derivative link
        fin = Text(
            "Same idea as the derivative: instant rate of change",
            font_size=26,
            color=GOLD,
            line_spacing=1.05,
        ).move_to(UP * 0.25)
        self.play(Write(fin), run_time=1.5)
        self.wait(max(0.05, d[7] - 1.5))
        self.play(
            FadeOut(fin), FadeOut(axes), FadeOut(axl), FadeOut(g), FadeOut(tang),
            run_time=0.85,
        )
