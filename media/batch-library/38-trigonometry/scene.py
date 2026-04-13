from manim import *
import numpy as np


class TrigGraphsFromCircleSyncedScene(Scene):
    D = [7.608, 7.248, 7.560, 7.968, 6.024, 8.856, 5.784, 6.864, 6.480, 5.736]

    def construct(self):
        d = self.D
        S = 0.55

        # seg 0
        t0 = Text("From circle to wave", font_size=42, color=GOLD).to_edge(UP, buff=0.35)
        s0 = Text("Spinning radius → sine and cosine graphs", font_size=26, color=WHITE)
        s0.next_to(t0, DOWN, buff=0.35)
        self.play(Write(t0), run_time=1.8)
        self.play(FadeIn(s0), run_time=1.2)
        self.wait(d[0] - 3.0)
        self.play(FadeOut(t0), FadeOut(s0), run_time=S)

        c_axes = Axes(
            x_range=[-1.3, 1.3, 0.5],
            y_range=[-1.3, 1.3, 0.5],
            x_length=3.2,
            y_length=3.2,
            axis_config={"include_numbers": False, "tip_width": 0.12, "tip_height": 0.12},
        ).shift(LEFT * 3.2 + UP * 0.35)
        cc = Circle(radius=1.35, color=WHITE, stroke_width=2.5).move_to(c_axes.c2p(0, 0))
        oc = np.array(c_axes.c2p(0, 0))

        def cpt(deg):
            r = np.radians(deg)
            return c_axes.c2p(np.cos(r), np.sin(r))

        theta = ValueTracker(0.0)

        def tip():
            return cpt(theta.get_value())

        rad = always_redraw(lambda: Line(oc, tip(), color=GOLD, stroke_width=2.8))
        td = always_redraw(lambda: Dot(tip(), radius=0.07, color=GREEN))

        g_axes = Axes(
            x_range=[0, 6.8, PI],
            y_range=[-1.35, 1.35, 0.5],
            x_length=5.8,
            y_length=3.0,
            axis_config={"include_numbers": False, "tip_width": 0.12, "tip_height": 0.12},
        ).shift(RIGHT * 2.45 + DOWN * 0.05)
        gx = MathTex(r"\theta", font_size=26).next_to(g_axes.x_axis.get_end(), DOWN, buff=0.15)
        gy = MathTex(r"y", font_size=26).next_to(g_axes.y_axis.get_end(), LEFT, buff=0.1)

        # seg 1
        cap1 = Text("Angle θ advances like time on the circle", font_size=22, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(Create(c_axes), Create(cc), run_time=1.9)
        self.add(rad, td)
        self.play(Write(cap1), run_time=1.2)
        self.play(theta.animate.set_value(100), run_time=2.0, rate_func=smooth)
        self.wait(d[1] - 5.1)
        self.play(FadeOut(cap1), run_time=S)

        # sine curve traced from height (x-axis on graph is radians)
        sin_graph = g_axes.plot(lambda x: np.sin(x), x_range=[0, 6.5], color=RED, stroke_width=3)
        sin_dot = always_redraw(
            lambda: Dot(
                g_axes.c2p(np.radians(theta.get_value()), np.sin(np.radians(theta.get_value()))),
                radius=0.07,
                color=RED,
            )
        )

        # seg 2
        self.play(Create(g_axes), Write(gx), Write(gy), run_time=1.8)
        cap2 = Text("Height of the tip → sine θ on the graph", font_size=22, color=RED).to_edge(DOWN, buff=0.35)
        self.play(Write(cap2), run_time=1.3)
        self.play(theta.animate.set_value(0), run_time=0.01)
        self.add(sin_dot)
        self.play(Create(sin_graph), theta.animate.set_value(360), run_time=3.0, rate_func=linear)
        self.wait(d[2] - 6.1)
        self.play(FadeOut(cap2), run_time=S)

        # seg 3 — plot vs angle axis wording
        cap3 = Text("Plot height versus angle — the sine wave appears", font_size=22, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap3), run_time=1.4)
        self.wait(d[3] - 1.4)
        self.play(FadeOut(cap3), run_time=S)

        # seg 4 — cosine
        cos_graph = g_axes.plot(lambda x: np.cos(x), x_range=[0, 6.5], color=BLUE, stroke_width=3)
        cap4 = Text("x-coordinate of the tip → cosine θ", font_size=22, color=BLUE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap4), run_time=1.2)
        self.play(Create(cos_graph), run_time=2.2)
        self.wait(d[4] - 3.4)
        self.play(FadeOut(cap4), run_time=S)

        # seg 5 — phase lead
        cap5 = Text("Cosine leads sine by a quarter cycle", font_size=22, color=GOLD).to_edge(DOWN, buff=0.35)
        self.play(Write(cap5), run_time=1.4)
        self.wait(d[5] - 1.4)
        self.play(FadeOut(cap5), run_time=S)

        # seg 6 — one revolution
        cap6 = Text("One full turn → one complete cycle on the axis", font_size=22, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap6), run_time=1.5)
        self.wait(d[6] - 1.5)
        self.play(FadeOut(cap6), run_time=S)

        # seg 7 — align peaks
        cap7 = Text("Peaks line up with top and bottom of the circle", font_size=22, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap7), run_time=1.5)
        self.wait(d[7] - 1.5)
        self.play(FadeOut(cap7), run_time=S)

        # seg 8 — on axes
        cap8 = Text("On an axis, one projection hits ±1, the other 0", font_size=22, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(Write(cap8), run_time=1.5)
        self.play(theta.animate.set_value(90), run_time=1.2, rate_func=smooth)
        self.wait(d[8] - 2.7)
        self.play(FadeOut(cap8), run_time=S)

        # seg 9 — takeaway
        self.remove(sin_dot, rad, td)
        take = Text("Rotation unrolled becomes the trig graphs", font_size=30, color=GOLD).move_to(UP * 0.2)
        self.play(
            FadeOut(c_axes), FadeOut(cc), FadeOut(g_axes), FadeOut(gx), FadeOut(gy),
            FadeOut(sin_graph), FadeOut(cos_graph),
            run_time=0.8,
        )
        self.play(Write(take), run_time=1.5)
        self.wait(d[9] - 0.8 - 1.5 - 0.75)
        self.play(FadeOut(take), run_time=0.75)
