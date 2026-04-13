from manim import *
import numpy as np


class ProjectionsTrigSyncedScene(Scene):
    D = [8.880, 9.168, 6.792, 8.112, 5.520, 6.888, 6.600, 6.696, 6.648, 6.624]

    def construct(self):
        d = self.D
        S = 0.55

        # seg 0
        title = Text("Sine and cosine as projections", font_size=40, color=GOLD).to_edge(UP, buff=0.35)
        sub = Text("Reading circular motion on two axes", font_size=26, color=WHITE)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(Write(title), run_time=2.0)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=1.5)
        self.wait(d[0] - 3.5)
        self.play(FadeOut(title), FadeOut(sub), run_time=S)

        axes = Axes(
            x_range=[-1.5, 1.5, 0.5],
            y_range=[-1.5, 1.5, 0.5],
            x_length=6,
            y_length=6,
            axis_config={"include_numbers": False, "tip_width": 0.15, "tip_height": 0.15},
        ).move_to(ORIGIN)
        xl = MathTex("x", font_size=28).next_to(axes.x_axis.get_end(), RIGHT, buff=0.12)
        yl = MathTex("y", font_size=28).next_to(axes.y_axis.get_end(), UP, buff=0.12)
        circle = Circle(radius=2, color=WHITE, stroke_width=2.5).move_to(axes.c2p(0, 0))
        origin = np.array(axes.c2p(0, 0))

        def circ_pt(deg):
            r = np.radians(deg)
            return axes.c2p(np.cos(r), np.sin(r))

        # seg 1
        self.play(Create(axes), Write(xl), Write(yl), run_time=2.3)
        self.play(Create(circle), run_time=1.4)
        p_deg = ValueTracker(35.0)

        def pt():
            return circ_pt(p_deg.get_value())

        dot = always_redraw(lambda: Dot(pt(), radius=0.09, color=GREEN))
        rad = always_redraw(lambda: Line(origin, pt(), color=GOLD, stroke_width=3))
        self.play(FadeIn(dot), Create(rad), run_time=1.5)
        self.wait(d[1] - 5.2)
        self.play(FadeOut(xl), FadeOut(yl), run_time=S)

        # seg 2 — vertical drop to x-axis
        vline = always_redraw(
            lambda: DashedLine(pt(), axes.c2p(np.cos(np.radians(p_deg.get_value())), 0), color=BLUE, stroke_width=2.5)
        )
        cap2 = Text("Drop to the x-axis — horizontal reach", font_size=24, color=BLUE).to_edge(DOWN, buff=0.4)
        self.add(vline)
        self.play(Write(cap2), run_time=1.4)
        self.play(p_deg.animate.set_value(120), run_time=2.2, rate_func=smooth)
        self.wait(d[2] - 1.4 - 2.2)
        self.play(FadeOut(cap2), run_time=S)

        # seg 3 — cosine label
        cos_lbl = MathTex(r"\text{reach} = \cos\theta", font_size=32, color=BLUE).to_edge(RIGHT, buff=0.3).shift(UP * 0.6)
        self.play(Write(cos_lbl), run_time=1.8)
        self.wait(d[3] - 1.8)
        self.play(FadeOut(cos_lbl), run_time=S)

        # seg 4 — horizontal to y-axis
        hline = always_redraw(
            lambda: DashedLine(pt(), axes.c2p(0, np.sin(np.radians(p_deg.get_value()))), color=RED, stroke_width=2.5)
        )
        cap4 = Text("Across to the y-axis — vertical rise", font_size=24, color=RED).to_edge(DOWN, buff=0.4)
        self.add(hline)
        self.play(Write(cap4), run_time=1.2)
        self.wait(d[4] - 1.2)
        self.play(FadeOut(cap4), run_time=S)

        # seg 5 — motion
        cap5 = Text("Climbing raises sine; cosine shrinks", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.play(Write(cap5), run_time=1.2)
        self.play(p_deg.animate.set_value(200), run_time=2.5, rate_func=smooth)
        self.wait(d[5] - 1.2 - 2.5)
        self.play(FadeOut(cap5), run_time=S)

        # seg 6 — overhead shadow metaphor
        cap6 = Text("Overhead light: shadow on the x-axis", font_size=24, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap6), run_time=1.5)
        self.play(p_deg.animate.set_value(300), run_time=2.0, rate_func=smooth)
        self.wait(d[6] - 1.5 - 2.0)
        self.play(FadeOut(cap6), run_time=S)

        # seg 7 — wall shadow
        cap7 = Text("Side light: shadow on the y-axis", font_size=24, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap7), run_time=1.5)
        self.play(p_deg.animate.set_value(40), run_time=2.0, rate_func=smooth)
        self.wait(d[7] - 1.5 - 2.0)
        self.play(FadeOut(cap7), run_time=S)

        # seg 8 — together
        cap8 = Text("Two perpendicular number lines tell the full story", font_size=22, color=GOLD).to_edge(DOWN, buff=0.35)
        self.play(Write(cap8), run_time=1.6)
        self.play(p_deg.animate.set_value(400), run_time=2.5, rate_func=linear)
        self.wait(d[8] - 1.6 - 2.5)
        self.play(FadeOut(cap8), run_time=S)

        # seg 9 — takeaway (include fade in segment)
        self.remove(vline, hline, rad)
        self.remove(dot)
        summ = VGroup(
            MathTex(r"\cos\theta:\ \text{horizontal projection}", font_size=28, color=BLUE),
            MathTex(r"\sin\theta:\ \text{vertical projection}", font_size=28, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(RIGHT * 2.5)
        self.play(axes.animate.scale(0.55).to_edge(LEFT, buff=0.35), circle.animate.scale(0.55).move_to(axes.c2p(0, 0)), run_time=1.2)
        self.play(Write(summ), run_time=2.0)
        self.wait(d[9] - 1.2 - 2.0 - 0.85)
        self.play(FadeOut(summ), FadeOut(axes), FadeOut(circle), run_time=0.85)
