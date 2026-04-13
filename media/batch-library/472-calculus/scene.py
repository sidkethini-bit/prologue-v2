from manim import *
import numpy as np


class DerivativeAsVelocityScene(Scene):
    D = [6.39, 5.52, 7.90, 8.35, 5.98, 7.27, 7.20, 7.61, 6.91, 6.17]
    SIL = {str(i): 0.65 for i in range(9)}

    def seg_done(self, i, d, elapsed, *to_fade):
        sil = self.SIL.get(str(i))
        fade_rt = 0.55 if sil is None else 0.65
        if sil is None:
            if to_fade:
                self.wait(max(0.0, d[i] - elapsed - fade_rt))
                self.play(FadeOut(VGroup(*to_fade)), run_time=fade_rt)
            else:
                self.wait(max(0.0, d[i] - elapsed))
        else:
            self.wait(max(0.0, d[i] - elapsed - fade_rt))
            if to_fade:
                self.play(FadeOut(VGroup(*to_fade)), run_time=fade_rt)
            else:
                self.wait(fade_rt)

    def construct(self):
        d = self.D

        # seg 0
        e = 0.0
        title = Text("Position and velocity", font_size=40, color=GOLD).to_edge(UP, buff=0.3)
        self.play(Write(title), run_time=0.8)
        e += 0.8
        t0 = Text("Position s(t) tells where something is at time t.", font_size=28, color=WHITE).next_to(title, DOWN, buff=0.4)
        self.play(FadeIn(t0), run_time=0.8)
        e += 0.8
        self.seg_done(0, d, e, title, t0)

        # seg 1
        e = 0.0
        ax1 = Axes(x_range=[0, 3.2, 1], y_range=[0, 5.5, 1], x_length=6.0, y_length=3.2, axis_config={"include_numbers": True, "font_size": 22})
        ax1.shift(UP * 0.35)
        labx = Text("t", font_size=30, color=BLUE).next_to(ax1.x_axis, RIGHT, buff=0.15)
        laby = Text("s", font_size=30, color=BLUE).next_to(ax1.y_axis, UP, buff=0.1)
        curve = ax1.plot(lambda t: 0.45 * t * t + 0.4, x_range=[0.15, 2.9], color=YELLOW, stroke_width=3)
        self.play(Create(ax1), run_time=0.9)
        e += 0.9
        self.play(Write(labx), Write(laby), Create(curve), run_time=1.0)
        e += 1.0
        cap = Text("Graph of s versus t", font_size=26, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap), run_time=0.7)
        e += 0.7
        self.seg_done(1, d, e, cap)

        # seg 2
        e = 0.0
        p = Dot(ax1.c2p(1.2, 0.45 * 1.2 * 1.2 + 0.4), color=RED, radius=0.08)
        self.play(FadeIn(p), run_time=0.6)
        e += 0.6
        tan = Line(ax1.c2p(0.85, 0.45 * 0.85 * 0.85 + 0.4), ax1.c2p(1.55, 0.45 * 1.55 * 1.55 + 0.4), color=GREEN, stroke_width=4)
        self.play(Create(tan), run_time=0.8)
        e += 0.8
        sm = Text("Smooth: small Δt → small Δs", font_size=26, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(sm), run_time=0.9)
        e += 0.9
        self.seg_done(2, d, e, p, sm)

        # seg 3
        e = 0.0
        eq = MathTex(r"\frac{ds}{dt} \text{ is speed}", font_size=36, color=GREEN).move_to(UP * 2.5)
        self.play(Write(eq), run_time=0.9)
        e += 0.9
        self.play(Indicate(tan, scale_factor=1.05), run_time=0.8)
        e += 0.8
        cap2 = Text("Derivative = rate position changes", font_size=24, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap2), run_time=0.8)
        e += 0.8
        self.seg_done(3, d, e, eq, cap2)

        # seg 4
        e = 0.0
        bridge = MathTex(r"v(t) = s'(t)", font_size=40, color=GOLD).move_to(DOWN * 2.35)
        self.play(Write(bridge), run_time=0.8)
        e += 0.8
        self.play(Indicate(curve, scale_factor=1.02), Indicate(tan, scale_factor=1.05), run_time=1.0)
        e += 1.0
        cap3 = Text("Slope on s–t graph is velocity", font_size=26, color=WHITE).to_edge(DOWN, buff=0.25)
        self.play(Write(cap3), run_time=0.8)
        e += 0.8
        self.seg_done(4, d, e, bridge, cap3)

        # seg 5
        e = 0.0
        self.play(FadeOut(ax1), FadeOut(labx), FadeOut(laby), FadeOut(curve), FadeOut(tan), run_time=0.6)
        e += 0.6
        ax2 = Axes(x_range=[0, 3.2, 1], y_range=[0, 3.5, 0.5], x_length=6.0, y_length=3.0, axis_config={"include_numbers": True, "font_size": 22})
        ax2.shift(UP * 0.2)
        vcurve = ax2.plot(lambda t: 0.9 * t, x_range=[0.15, 2.9], color=ORANGE, stroke_width=3)
        lv = Text("t", font_size=28, color=BLUE).next_to(ax2.x_axis, RIGHT, buff=0.12)
        lv2 = Text("v", font_size=28, color=ORANGE).next_to(ax2.y_axis, UP, buff=0.08)
        self.play(Create(ax2), run_time=0.8)
        e += 0.8
        self.play(Create(vcurve), Write(lv), Write(lv2), run_time=1.0)
        e += 1.0
        cap4 = Text("Velocity on its own axes", font_size=28, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap4), run_time=0.7)
        e += 0.7
        self.seg_done(5, d, e, ax2, lv, lv2, vcurve, cap4)

        # seg 6
        e = 0.0
        dmark = Dot(ax2.c2p(1.2, 0.9 * 1.2), color=RED, radius=0.08)
        arr = Arrow(ax2.c2p(1.2, 0), ax2.c2p(1.2, 0.9 * 1.2), buff=0, color=RED, stroke_width=4, max_tip_length_to_length_ratio=0.2)
        self.play(FadeIn(dmark), GrowFromCenter(arr), run_time=0.8)
        e += 0.8
        cap5 = Text("Each time t: height v equals slope of s-graph", font_size=24, color=WHITE).to_edge(DOWN, buff=0.28)
        self.play(Write(cap5), run_time=0.9)
        e += 0.9
        self.seg_done(6, d, e, dmark, arr, cap5)

        # seg 7
        e = 0.0
        note = VGroup(
            Text("Steep s(t) → large v", font_size=28, color=YELLOW),
            Text("Flat s(t) → v near 0", font_size=28, color=TEAL),
        ).arrange(DOWN, buff=0.35).move_to(UP * 2.45)
        self.play(Write(note), run_time=1.0)
        e += 1.0
        self.play(Indicate(vcurve, scale_factor=1.02), run_time=0.8)
        e += 0.8
        self.seg_done(7, d, e, note)

        # seg 8
        e = 0.0
        m = MathTex(r"v = \frac{ds}{dt} \text{ is a new function of } t", font_size=32, color=WHITE).move_to(DOWN * 2.2)
        self.play(Write(m), run_time=1.1)
        e += 1.1
        self.play(Indicate(ax2, scale_factor=1.01), run_time=0.8)
        e += 0.8
        self.seg_done(8, d, e, m)

        # seg 9
        e = 0.0
        fin = Text("Linking the two graphs encodes rate of change.", font_size=28, color=GOLD).move_to(ORIGIN + UP * 0.1)
        self.play(FadeIn(fin), run_time=0.9)
        e += 0.9
        self.play(Indicate(fin, scale_factor=1.03), run_time=0.8)
        e += 0.8
        self.seg_done(9, d, e, fin)
        self.wait(0.5)
