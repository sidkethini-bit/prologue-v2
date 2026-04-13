from manim import *
import numpy as np


class PolarCoordsSyncedScene(Scene):
    D = [5.304, 6.288, 5.232, 5.64, 6.096, 5.904, 5.664, 6.096]
    SIL = {"0": 0.5, "1": 0.5, "2": 0.5, "3": 0.5, "4": 0.5, "5": 0.5, "6": 0.55}

    def seg_done(self, i, d, elapsed, *to_fade):
        sil = self.SIL.get(str(i))
        fade_rt = 0.55 if sil is None else sil
        if sil is None:
            if to_fade:
                self.wait(max(0.12, d[i] - elapsed - fade_rt))
                self.play(FadeOut(VGroup(*to_fade)), run_time=fade_rt)
            else:
                self.wait(max(0.12, d[i] - elapsed))
        else:
            self.wait(max(0.12, d[i] - elapsed))
            if to_fade:
                self.play(FadeOut(VGroup(*to_fade)), run_time=fade_rt)
            else:
                self.wait(sil)

    def construct(self):
        d = self.D
        plane = PolarPlane(azimuth_step=PI / 2, radius_step=1, size=6)
        plane.move_to(ORIGIN)
        origin = plane.get_origin()

        # seg 0
        t0 = 0.0
        title = Text("Polar coordinates", font_size=40, color=GOLD).to_edge(UP, buff=0.3)
        sub = Text("(r, θ) instead of (x, y)", font_size=28, color=WHITE)
        sub.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=1.0)
        self.play(FadeIn(sub), run_time=0.9)
        t0 += 1.9
        self.seg_done(0, d, t0, title, sub)

        # seg 1
        t1 = 0.0
        self.play(Create(plane), run_time=1.8)
        t1 += 1.8
        r_arrow = Arrow(origin, plane.pr2pt(1.8, 40 * DEGREES), buff=0, color=BLUE, stroke_width=4)
        th_arc = Arc(radius=0.9, start_angle=0, angle=40 * DEGREES, arc_center=origin, color=YELLOW)
        r_lbl = MathTex("r", font_size=36, color=BLUE).next_to(r_arrow.get_center(), UR, buff=0.1)
        th_lbl = MathTex(r"\theta", font_size=32, color=YELLOW)
        th_lbl.move_to(origin + 0.55 * (np.cos(20 * DEGREES) * RIGHT + np.sin(20 * DEGREES) * UP))
        leg = VGroup(
            Text("r = distance from the origin", font_size=24, color=BLUE),
            Text("θ = angle from the +x axis", font_size=24, color=YELLOW),
        ).arrange(DOWN, aligned_edge=LEFT).to_edge(DOWN, buff=0.35)
        self.play(GrowArrow(r_arrow), Write(r_lbl), run_time=1.1)
        t1 += 1.1
        self.play(Create(th_arc), Write(th_lbl), run_time=1.0)
        t1 += 1.0
        self.play(Write(leg), run_time=1.2)
        t1 += 1.2
        self.seg_done(1, d, t1, leg, th_arc, th_lbl)

        # seg 2 — circle r fixed
        t2 = 0.0
        dot = Dot(plane.pr2pt(1.8, 40 * DEGREES), color=GREEN)
        circle = plane.plot(lambda th: 1.8, x_range=(0, TAU), color=GREEN, stroke_width=3)
        cap2 = Text("Fix r, sweep θ — the tip traces a circle", font_size=26, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(dot), run_time=0.5)
        t2 += 0.5
        self.play(Create(circle), Write(cap2), run_time=1.2)
        t2 += 1.2
        tracker = ValueTracker(40 * DEGREES)

        def moving():
            return Dot(plane.pr2pt(1.8, tracker.get_value()), color=GREEN, radius=0.08)

        m = always_redraw(moving)
        self.add(m)
        self.remove(dot)
        self.play(tracker.animate.set_value(40 * DEGREES + TAU), run_time=2.2, rate_func=linear)
        t2 += 2.2
        self.remove(m)
        self.seg_done(2, d, t2, cap2, circle, r_arrow, r_lbl)

        # seg 3 — spiral
        t3 = 0.0
        spr = plane.plot(lambda th: 0.22 * th, x_range=(0, 6 * PI), color=RED, stroke_width=3)
        cap3 = Text("Let r grow as θ moves — an outward spiral", font_size=26, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Create(spr), Write(cap3), run_time=1.8)
        t3 += 1.8
        self.play(Indicate(spr, color=YELLOW), run_time=1.0)
        t3 += 1.0
        self.seg_done(3, d, t3, spr, cap3)

        # seg 4 — cardioid-like
        t4 = 0.0
        heart = plane.plot(lambda th: 1.2 * (1 + np.cos(th)), x_range=(0, TAU), color=PURPLE, stroke_width=3)
        eq = MathTex(r"r = 1 + \cos\theta", font_size=34, color=PURPLE).to_corner(UR).shift(DOWN * 0.5 + LEFT * 0.2)
        cap4 = Text("Polar equations trace loops, dents, even heart shapes", font_size=24, color=WHITE)
        cap4.to_edge(DOWN, buff=0.35)
        self.play(Create(heart), Write(eq), run_time=1.6)
        t4 += 1.6
        self.play(Write(cap4), run_time=1.2)
        t4 += 1.2
        self.seg_done(4, d, t4, heart, eq, cap4)

        # seg 5
        t5 = 0.0
        rose = plane.plot(lambda th: 1.3 * np.cos(3 * th), x_range=(0, TAU), color=ORANGE, stroke_width=3)
        cap5 = Text("θ is the parameter — the curve draws as the angle advances", font_size=24, color=WHITE)
        cap5.to_edge(DOWN, buff=0.35)
        self.play(Create(rose), Write(cap5), run_time=1.8)
        t5 += 1.8
        self.play(Indicate(rose, color=YELLOW, scale_factor=1.02), run_time=1.1)
        t5 += 1.1
        self.seg_done(5, d, t5, rose, cap5)

        # seg 6
        t6 = 0.0
        pet = plane.plot(lambda th: 1.25 * np.sin(4 * th), x_range=(0, TAU), color=TEAL, stroke_width=3)
        cap6 = Text("Petals and symmetry pop out — harder to see in plain x–y form", font_size=22, color=WHITE)
        cap6.to_edge(DOWN, buff=0.32)
        self.play(Create(pet), Write(cap6), run_time=1.7)
        t6 += 1.7
        self.play(Indicate(pet, color=GOLD), run_time=1.0)
        t6 += 1.0
        self.seg_done(6, d, t6, pet, cap6)

        # seg 7
        t7 = 0.0
        self.play(FadeOut(plane), run_time=0.7)
        t7 += 0.7
        conv = VGroup(
            MathTex(r"x = r\cos\theta", font_size=38, color=BLUE),
            MathTex(r"y = r\sin\theta", font_size=38, color=RED),
        ).arrange(DOWN, buff=0.45).move_to(UP * 0.35)
        cap7 = Text("Convert back to rectangular with these identities", font_size=26, color=WHITE)
        cap7.to_edge(DOWN, buff=0.4)
        self.play(Write(conv), run_time=1.5)
        t7 += 1.5
        self.play(Write(cap7), run_time=1.1)
        t7 += 1.1
        self.seg_done(7, d, t7, conv, cap7)
