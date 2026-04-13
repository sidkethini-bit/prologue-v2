from manim import *
import numpy as np


class CanSurfaceMinScene(Scene):
    D = [6.70, 6.72, 7.56, 6.82, 6.05, 6.34, 6.22, 6.41, 7.13, 5.83]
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
        V0 = 1.0

        def S_of_r(r):
            h = V0 / (PI * r * r)
            return 2 * PI * r * h + 2 * PI * r * r

        e = 0.0
        title = Text("Minimize can surface area for fixed volume", font_size=32, color=GOLD).to_edge(UP, buff=0.28)
        self.play(Write(title), run_time=0.85)
        e += 0.85
        self.seg_done(0, d, e, title)

        e = 0.0
        body = Rectangle(width=1.1, height=1.8, color=BLUE, stroke_width=3, fill_opacity=0.2).shift(LEFT * 2.5)
        lid1 = Ellipse(width=1.1, height=0.28, color=BLUE, stroke_width=3).move_to(body.get_top())
        lid2 = Ellipse(width=1.1, height=0.28, color=BLUE, stroke_width=3).move_to(body.get_bottom())
        can = VGroup(lid2, body, lid1)
        self.play(Create(can), run_time=1.0)
        e += 1.0
        cap = Text("Cylinder: volume fixed, radius and height linked", font_size=26, color=WHITE).to_edge(DOWN, buff=0.32)
        self.play(Write(cap), run_time=0.8)
        e += 0.8
        self.seg_done(1, d, e, cap)

        e = 0.0
        vlab = MathTex(r"V=\pi r^2 h = \text{const}", font_size=32, color=YELLOW).move_to(UP * 2.25)
        self.play(Write(vlab), run_time=0.9)
        e += 0.9
        self.seg_done(2, d, e, vlab)

        e = 0.0
        slab = MathTex(r"S = 2\pi r h + 2\pi r^2", font_size=34, color=TEAL).move_to(DOWN * 2.25)
        self.play(Write(slab), run_time=0.9)
        e += 0.9
        self.seg_done(3, d, e, slab)

        e = 0.0
        sub = MathTex(r"h=\dfrac{V}{\pi r^2}\Rightarrow S(r)", font_size=32, color=WHITE).move_to(UP * 2.15)
        self.play(Write(sub), run_time=0.95)
        e += 0.95
        self.seg_done(4, d, e, sub)

        e = 0.0
        ax = Axes(x_range=[0.35, 2.4, 0.5], y_range=[10, 28, 4], x_length=8.0, y_length=2.8, axis_config={"include_numbers": True, "font_size": 20})
        ax.shift(RIGHT * 0.35 + DOWN * 0.15)
        gr = ax.plot(S_of_r, x_range=[0.38, 2.35], color=ORANGE, stroke_width=3)
        self.play(FadeOut(can), run_time=0.5)
        e += 0.5
        self.play(Create(ax), Create(gr), run_time=1.1)
        e += 1.1
        xlab = Text("radius r", font_size=26, color=BLUE).next_to(ax.x_axis, DOWN, buff=0.2)
        ylab = Text("surface S", font_size=26, color=ORANGE).next_to(ax.y_axis, UP, buff=0.05)
        self.play(Write(xlab), Write(ylab), run_time=0.75)
        e += 0.75
        self.seg_done(5, d, e, xlab, ylab)

        e = 0.0
        rmin = (V0 / (2 * PI)) ** (1 / 3)
        dot = Dot(ax.c2p(rmin, S_of_r(rmin)), color=RED, radius=0.1)
        self.play(FadeIn(dot), run_time=0.65)
        e += 0.65
        cap2 = Text("Calculus: set dS/dr = 0 for the cheapest radius", font_size=24, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap2), run_time=0.85)
        e += 0.85
        self.seg_done(6, d, e, cap2)

        e = 0.0
        tan = Line(ax.c2p(rmin - 0.25, S_of_r(rmin)), ax.c2p(rmin + 0.25, S_of_r(rmin)), color=GREEN, stroke_width=4)
        self.play(Create(tan), run_time=0.65)
        e += 0.65
        cap3 = Text("Minimum balances wall cost versus lid growth", font_size=24, color=TEAL).move_to(UP * 2.2)
        self.play(Write(cap3), run_time=0.8)
        e += 0.8
        self.seg_done(7, d, e, tan, cap3)

        e = 0.0
        ratio = Text("Optimal cans have height about equal to diameter", font_size=24, color=GOLD).move_to(DOWN * 2.35)
        self.play(Write(ratio), run_time=0.85)
        e += 0.85
        self.seg_done(8, d, e, ratio)

        e = 0.0
        fin = Text("The cost curve shows the trade-off before you differentiate.", font_size=26, color=WHITE).move_to(ORIGIN + UP * 0.1)
        self.play(FadeIn(fin), run_time=0.85)
        e += 0.85
        self.play(Indicate(gr, scale_factor=1.01), run_time=0.8)
        e += 0.8
        self.seg_done(9, d, e, fin)
        self.wait(0.5)
