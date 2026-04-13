from manim import *
import numpy as np


class PhaseShiftTrigSyncedScene(Scene):
    D = [5.496, 7.392, 9.432, 6.912, 7.920, 8.352, 8.016, 6.720, 7.416, 8.544]

    def construct(self):
        d = self.D
        S = 0.55

        # seg 0
        t0 = Text("Phase shift in trig graphs", font_size=40, color=GOLD).to_edge(UP, buff=0.35)
        s0 = Text("Slide the wave left or right", font_size=26, color=WHITE)
        s0.next_to(t0, DOWN, buff=0.35)
        self.play(Write(t0), run_time=1.4)
        self.play(FadeIn(s0), run_time=1.0)
        self.wait(d[0] - 2.4)
        self.play(FadeOut(t0), FadeOut(s0), run_time=S)

        axes = Axes(
            x_range=[-1, 7, 1],
            y_range=[-1.4, 1.4, 0.5],
            x_length=10,
            y_length=3.2,
            axis_config={"include_numbers": True, "font_size": 20, "tip_width": 0.12, "tip_height": 0.12},
        ).shift(DOWN * 0.35)
        yl = MathTex(r"y", font_size=28).next_to(axes.y_axis.get_end(), LEFT, buff=0.12)
        xl = MathTex(r"x", font_size=28).next_to(axes.x_axis.get_end(), DOWN, buff=0.15)

        # seg 1
        g0 = axes.plot(lambda x: np.sin(x), x_range=[-0.5, 6.8], color=BLUE, stroke_width=3.5)
        cap1 = MathTex(r"y = \sin x", font_size=36, color=BLUE).to_corner(UR, buff=0.35)
        self.play(Create(axes), Write(xl), Write(yl), run_time=1.8)
        self.play(Create(g0), Write(cap1), run_time=1.6)
        self.wait(d[1] - 3.4)
        self.play(FadeOut(cap1), run_time=S)

        # seg 2 — sin(x - c) shifts right
        c = 1.1
        g1 = axes.plot(lambda x: np.sin(x - c), x_range=[-0.5 + c, 6.8], color=RED, stroke_width=3.5)
        cap2 = MathTex(r"y = \sin(x - c),\ c>0", font_size=34, color=RED).to_corner(UR, buff=0.3)
        self.play(Create(g1), Write(cap2), run_time=2.2)
        self.play(Indicate(g1, scale_factor=1.02), run_time=1.2)
        self.wait(d[2] - 3.4)
        self.play(FadeOut(cap2), run_time=S)

        # seg 3 — sin(x + c) shifts left
        g2 = axes.plot(lambda x: np.sin(x + 0.9), x_range=[-0.5, 6.8], color=GREEN, stroke_width=2.8)
        cap3 = MathTex(r"\sin(x+c)\ \text{shifts left}", font_size=30, color=GREEN).to_edge(DOWN, buff=0.4)
        self.play(Create(g2), Write(cap3), run_time=1.8)
        self.wait(d[3] - 1.8)
        self.play(FadeOut(cap3), FadeOut(g2), run_time=S)

        # seg 4 — cos as shifted sin
        self.play(FadeOut(g1), run_time=0.35)
        cap4 = MathTex(r"\cos x = \sin\left(x + \frac{\pi}{2}\right)", font_size=32, color=YELLOW).to_edge(DOWN, buff=0.42)
        gcos = axes.plot(lambda x: np.cos(x), x_range=[-0.5, 6.8], color=YELLOW, stroke_width=3.2)
        self.play(Transform(g0, gcos), run_time=1.6)
        self.play(Write(cap4), run_time=1.5)
        self.wait(d[4] - 0.35 - 1.6 - 1.5)
        self.play(FadeOut(cap4), run_time=S)

        # seg 5 — frequency vs phase
        cap5 = Text("Changing the multiplier on x alters period — not the same as phase", font_size=22, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap5), run_time=2.2)
        self.wait(d[5] - 2.2)
        self.play(FadeOut(cap5), run_time=S)

        # seg 6 — amplitude separate
        cap6 = Text("Phase only retimes peaks; amplitude and period are separate knobs", font_size=22, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap6), run_time=2.0)
        self.wait(d[6] - 2.0)
        self.play(FadeOut(cap6), run_time=S)

        # seg 7 — unit circle start angle
        cap7 = Text("On the circle, phase picks the starting angle at time zero", font_size=22, color=GOLD).to_edge(DOWN, buff=0.32)
        self.play(Write(cap7), run_time=1.9)
        self.wait(d[7] - 1.9)
        self.play(FadeOut(cap7), run_time=S)

        # seg 8 — engineering
        cap8 = Text("Aligning phase can boost signals or cancel noise", font_size=22, color=BLUE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap8), run_time=1.6)
        self.wait(d[8] - 1.6)
        self.play(FadeOut(cap8), run_time=S)

        # seg 9 — recap
        self.play(FadeOut(g0), FadeOut(axes), FadeOut(xl), FadeOut(yl), run_time=0.6)
        recap = VGroup(
            MathTex(r"x - c:\ \text{shift right}", font_size=32, color=RED),
            MathTex(r"x + c:\ \text{shift left}", font_size=32, color=GREEN),
        ).arrange(DOWN, buff=0.5).move_to(ORIGIN)
        self.play(Write(recap), run_time=2.0)
        self.wait(d[9] - 0.6 - 2.0 - 0.75)
        self.play(FadeOut(recap), run_time=0.75)
