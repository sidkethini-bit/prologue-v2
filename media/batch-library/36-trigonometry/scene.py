from manim import *
import numpy as np


class UnitCircleSyncedScene(Scene):
    D = [6.36, 6.552, 7.512, 5.784, 5.736, 5.376, 5.904, 6.0, 6.96, 6.744]

    def construct(self):
        d = self.D
        S = 0.55

        # seg 0
        title = Text("The Unit Circle", font_size=44, color=GOLD).to_edge(UP, buff=0.35)
        sub = Text("Radius 1 at the origin in the x–y plane", font_size=26, color=WHITE)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(Write(title), run_time=1.8)
        self.play(FadeIn(sub, shift=UP * 0.12), run_time=1.2)
        self.wait(d[0] - 3.0)
        self.play(FadeOut(title), FadeOut(sub), run_time=S)

        # seg 1
        axes = Axes(
            x_range=[-1.5, 1.5, 0.5],
            y_range=[-1.5, 1.5, 0.5],
            x_length=6,
            y_length=6,
            axis_config={"include_numbers": False, "tip_width": 0.15, "tip_height": 0.15},
        ).move_to(LEFT * 1.2)
        xl = MathTex("x", font_size=28).next_to(axes.x_axis.get_end(), RIGHT, buff=0.12)
        yl = MathTex("y", font_size=28).next_to(axes.y_axis.get_end(), UP, buff=0.12)
        circle = Circle(radius=2, color=WHITE, stroke_width=2.5).move_to(axes.c2p(0, 0))
        self.play(Create(axes), Write(xl), Write(yl), run_time=2.0)
        self.play(Create(circle), run_time=1.2)
        self.wait(d[1] - 3.2)
        self.play(FadeOut(xl), FadeOut(yl), run_time=S)

        # seg 2
        angle_note = Text("Angle θ is measured from the positive x-axis", font_size=26, color=YELLOW)
        angle_note.to_edge(DOWN, buff=0.4)
        origin = np.array(axes.c2p(0, 0))

        def circ_pt(deg):
            r = np.radians(deg)
            return axes.c2p(np.cos(r), np.sin(r))

        r0 = Line(origin, circ_pt(40), color=GOLD, stroke_width=3)
        arc0 = Arc(radius=0.45, start_angle=0, angle=np.radians(40), arc_center=origin, color=YELLOW)
        th = MathTex(r"\theta", font_size=30, color=YELLOW).move_to(axes.c2p(0.35, 0.22))
        self.play(Create(r0), Create(arc0), Write(th), run_time=2.2)
        self.play(Write(angle_note), run_time=1.4)
        self.wait(d[2] - 3.6)
        self.play(FadeOut(angle_note), FadeOut(arc0), FadeOut(th), run_time=S)
        self.remove(r0)

        # seg 3
        r1 = Line(origin, circ_pt(40), color=GOLD, stroke_width=3)
        dot = Dot(circ_pt(40), radius=0.08, color=GREEN)
        cos_l = DashedLine(circ_pt(40), axes.c2p(np.cos(np.radians(40)), 0), color=BLUE, stroke_width=2.5)
        sin_l = DashedLine(circ_pt(40), axes.c2p(0, np.sin(np.radians(40))), color=RED, stroke_width=2.5)
        lbl = VGroup(
            MathTex(r"x = \cos\theta", font_size=28, color=BLUE),
            MathTex(r"y = \sin\theta", font_size=28, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT).to_edge(RIGHT, buff=0.35).shift(UP * 0.8)
        self.play(Create(r1), GrowFromCenter(dot), run_time=1.4)
        self.play(Create(cos_l), Create(sin_l), run_time=1.2)
        self.play(Write(lbl), run_time=1.2)
        self.wait(d[3] - 3.8)
        self.play(FadeOut(lbl), run_time=S)

        # seg 4 — 0°
        self.play(FadeOut(cos_l), FadeOut(sin_l), FadeOut(dot), FadeOut(r1), run_time=0.4)
        r2 = Line(origin, circ_pt(0), color=GOLD, stroke_width=3)
        d0 = Dot(circ_pt(0), radius=0.08, color=GREEN)
        cap4 = Text("On the right: cos = 1, sin = 0", font_size=26, color=WHITE).to_edge(DOWN, buff=0.4)
        self.play(Create(r2), GrowFromCenter(d0), run_time=1.5)
        self.play(Write(cap4), run_time=1.2)
        self.wait(d[4] - 0.4 - 1.5 - 1.2)
        self.play(FadeOut(cap4), run_time=S)

        # seg 5 — 90°
        self.play(FadeOut(d0), run_time=0.3)
        r3 = Line(origin, circ_pt(90), color=GOLD, stroke_width=3)
        d9 = Dot(circ_pt(90), radius=0.08, color=GREEN)
        cap5 = Text("At the top: cos = 0, sin = 1", font_size=26, color=WHITE).to_edge(DOWN, buff=0.4)
        self.play(ReplacementTransform(r2, r3), GrowFromCenter(d9), run_time=1.6)
        self.play(Write(cap5), run_time=1.2)
        self.wait(d[5] - 0.3 - 1.6 - 1.2)
        self.play(FadeOut(cap5), run_time=S)

        # seg 6 — 180 and 270
        self.play(FadeOut(d9), run_time=0.2)
        r4 = Line(origin, circ_pt(180), color=GOLD, stroke_width=3)
        d18 = Dot(circ_pt(180), radius=0.08, color=GREEN)
        cap6a = Text("At 180°: cos = −1", font_size=26, color=WHITE).to_edge(DOWN, buff=0.55)
        self.play(ReplacementTransform(r3, r4), GrowFromCenter(d18), run_time=1.1)
        self.play(Write(cap6a), run_time=0.85)
        self.wait(0.75)
        self.play(FadeOut(cap6a), run_time=0.25)
        r5 = Line(origin, circ_pt(270), color=GOLD, stroke_width=3)
        d27 = Dot(circ_pt(270), radius=0.08, color=GREEN)
        cap6b = Text("At 270°: sin = −1", font_size=26, color=WHITE).to_edge(DOWN, buff=0.55)
        self.play(ReplacementTransform(r4, r5), Transform(d18, d27), run_time=1.15)
        self.play(Write(cap6b), run_time=0.85)
        self.wait(d[6] - (0.2 + 1.1 + 0.85 + 0.75 + 0.25 + 1.15 + 0.85))
        self.play(FadeOut(cap6b), run_time=S)

        # seg 7 — full rotation
        self.remove(d18)
        self.remove(r5)
        tracker = ValueTracker(270)

        def tip():
            return circ_pt(tracker.get_value() % 360)

        r_line = always_redraw(lambda: Line(origin, tip(), color=GOLD, stroke_width=3))
        m_dot = always_redraw(lambda: Dot(tip(), radius=0.08, color=GREEN))
        cap7 = Text("One full turn — sine and cosine cycle together", font_size=24, color=WHITE)
        cap7.to_edge(DOWN, buff=0.35)
        self.add(r_line, m_dot)
        self.play(Write(cap7), run_time=1.2)
        self.play(tracker.animate.set_value(270 + 360), run_time=3.2, rate_func=linear)
        self.wait(d[7] - 4.4)
        self.remove(r_line, m_dot)
        self.play(FadeOut(cap7), run_time=S)

        # seg 8 — identity
        id_title = Text("Pythagorean identity", font_size=36, color=GOLD).to_edge(UP, buff=0.35)
        ident = MathTex(r"\cos^2\theta + \sin^2\theta = 1", font_size=40, color=WHITE)
        ident[0][0:4].set_color(BLUE)
        ident[0][5:9].set_color(RED)
        ident.move_to(RIGHT * 2.2 + UP * 0.3)
        self.play(Write(id_title), run_time=1.2)
        self.play(Write(ident), run_time=2.0)
        self.wait(d[8] - 3.2)
        self.play(FadeOut(id_title), FadeOut(ident), run_time=S)

        # seg 9 — takeaway
        geom = VGroup(axes, circle)
        self.play(geom.animate.scale(0.55).move_to(LEFT * 3.2 + UP * 0.2), run_time=1.2)
        take = MathTex(r"(\cos\theta,\ \sin\theta)", font_size=38, color=GOLD)
        take.move_to(RIGHT * 2.0)
        t2 = Text("Every point on the circle", font_size=26, color=WHITE)
        t2.next_to(take, UP, buff=0.4)
        self.play(Write(t2), Write(take), run_time=2.2)
        self.wait(d[9] - 1.2 - 2.2 - 0.9)
        self.play(FadeOut(t2), FadeOut(take), FadeOut(geom), run_time=0.9)
