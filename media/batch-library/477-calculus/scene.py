from manim import *
import numpy as np


class TaylorErrorShadeScene(Scene):
    D = [6.41, 5.95, 6.63, 7.27, 7.11, 6.99, 6.41, 6.31, 7.11, 6.00]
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

    def gap(self, ax, f_hi, f_lo, x0, x1, n=40):
        xs = np.linspace(x0, x1, n)
        pts = [ax.c2p(x, f_hi(x)) for x in xs]
        pts += [ax.c2p(x, f_lo(x)) for x in reversed(xs)]
        return Polygon(*pts, color=RED, fill_opacity=0.42, stroke_width=0)

    def construct(self):
        d = self.D
        ax = Axes(x_range=[0, 2.2, 0.5], y_range=[0, 1.6, 0.5], x_length=9.0, y_length=3.2, axis_config={"include_numbers": True, "font_size": 22})
        ax.shift(DOWN * 0.25)
        true_g = ax.plot(lambda x: np.sin(x), x_range=[0.05, 2.05], color=YELLOW, stroke_width=3)

        e = 0.0
        title = Text("Taylor polynomials and the error gap", font_size=34, color=GOLD).to_edge(UP, buff=0.28)
        self.play(Write(title), run_time=0.85)
        e += 0.85
        self.seg_done(0, d, e, title)

        e = 0.0
        self.play(Create(ax), Create(true_g), run_time=1.0)
        e += 1.0
        tlab = MathTex(r"y=\sin x", font_size=32, color=YELLOW).next_to(ax, UR, buff=0.02)
        self.play(Write(tlab), run_time=0.75)
        e += 0.75
        self.seg_done(1, d, e, tlab)

        e = 0.0
        p0 = ax.plot(lambda x: 0 * x, x_range=[0.05, 2.05], color=GRAY, stroke_width=2)
        self.play(Create(p0), run_time=0.7)
        e += 0.7
        cap = Text("Constant term matches value at zero", font_size=26, color=WHITE).to_edge(DOWN, buff=0.32)
        self.play(Write(cap), run_time=0.8)
        e += 0.8
        g0 = self.gap(ax, lambda x: np.sin(x), lambda x: 0 * x, 0.15, 1.85)
        self.play(FadeIn(g0), run_time=0.65)
        e += 0.65
        self.seg_done(2, d, e, cap, g0, p0)

        e = 0.0
        self.play(FadeOut(g0), run_time=0.5)
        e += 0.5
        p1 = ax.plot(lambda x: x, x_range=[0.05, 2.05], color=BLUE, stroke_width=3)
        self.play(Create(p1), run_time=0.75)
        e += 0.75
        cap2 = Text("Linear Taylor term matches slope at the center", font_size=24, color=WHITE).move_to(UP * 2.25)
        self.play(Write(cap2), run_time=0.85)
        e += 0.85
        g1 = self.gap(ax, lambda x: np.sin(x), lambda x: x, 0.15, 1.85)
        self.play(FadeIn(g1), run_time=0.65)
        e += 0.65
        self.seg_done(3, d, e, cap2, g1)

        e = 0.0
        self.play(FadeOut(g1), run_time=0.5)
        e += 0.5
        p3 = ax.plot(lambda x: x - x ** 3 / 6, x_range=[0.05, 2.05], color=GREEN, stroke_width=3)
        self.play(Create(p3), run_time=0.8)
        e += 0.8
        cap3 = Text("Cubic correction shrinks the mismatch", font_size=26, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap3), run_time=0.8)
        e += 0.8
        g2 = self.gap(ax, lambda x: np.sin(x), lambda x: x - x ** 3 / 6, 0.15, 1.85)
        self.play(FadeIn(g2), run_time=0.65)
        e += 0.65
        self.seg_done(4, d, e, cap3, g2)

        e = 0.0
        shade = Text("Shaded sliver = visual error on the interval", font_size=26, color=RED).move_to(UP * 2.2)
        self.play(Write(shade), run_time=0.85)
        e += 0.85
        self.play(Indicate(g2, scale_factor=1.02), run_time=0.8)
        e += 0.8
        self.seg_done(5, d, e, shade)

        e = 0.0
        self.play(Indicate(p3, scale_factor=1.02), run_time=0.85)
        e += 0.85
        cap4 = Text("More terms usually shrink the gap near the expansion point", font_size=22, color=TEAL).to_edge(DOWN, buff=0.28)
        self.play(Write(cap4), run_time=0.9)
        e += 0.9
        self.seg_done(6, d, e, cap4)

        e = 0.0
        warn = Text("Far from center, series may diverge — radius matters", font_size=22, color=ORANGE).move_to(UP * 2.15)
        self.play(Write(warn), run_time=0.9)
        e += 0.9
        self.seg_done(7, d, e, warn)

        e = 0.0
        rem = Text("Remainder bounds formalize what the shading suggests", font_size=24, color=WHITE).move_to(DOWN * 2.35)
        self.play(Write(rem), run_time=0.85)
        e += 0.85
        self.seg_done(8, d, e, rem)

        e = 0.0
        fin = Text("Watch the red gap thin as the polynomial gains terms.", font_size=26, color=GOLD).move_to(ORIGIN + UP * 0.05)
        self.play(FadeIn(fin), run_time=0.85)
        e += 0.85
        self.play(Indicate(true_g, scale_factor=1.01), Indicate(p3, scale_factor=1.02), run_time=0.9)
        e += 0.9
        self.seg_done(9, d, e, fin)
        self.wait(0.5)
