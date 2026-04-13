from manim import *
import numpy as np


class RiemannRulesCompareScene(Scene):
    D = [6.41, 6.19, 6.79, 7.03, 6.82, 6.46, 7.25, 7.25, 6.55, 5.76]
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

    def rects(self, ax, mode):
        a, b = 0.4, 2.6
        n = 3
        dx = (b - a) / n
        f = lambda x: 0.15 * x * x + 0.5
        rg = VGroup()
        for k in range(n):
            xl = a + k * dx
            xr = xl + dx
            if mode == "left":
                xm = xl
            elif mode == "right":
                xm = xr
            elif mode == "mid":
                xm = xl + dx / 2
            else:
                xm = xl
            yl, yr = f(xl), f(xr)
            if mode == "trap":
                poly = Polygon(ax.c2p(xl, 0), ax.c2p(xl, yl), ax.c2p(xr, yr), ax.c2p(xr, 0), fill_opacity=0.35, stroke_width=1, color=BLUE)
            else:
                ym = f(xm)
                poly = Polygon(ax.c2p(xl, 0), ax.c2p(xl, ym), ax.c2p(xr, ym), ax.c2p(xr, 0), fill_opacity=0.35, stroke_width=1, color=BLUE)
            rg.add(poly)
        return rg

    def mini_axes(self):
        ax = Axes(x_range=[0, 3, 1], y_range=[0, 2, 0.5], x_length=2.35, y_length=1.55, axis_config={"include_numbers": False, "font_size": 16})
        gr = ax.plot(lambda x: 0.15 * x * x + 0.5, x_range=[0.35, 2.75], color=YELLOW, stroke_width=2)
        return ax, gr

    def construct(self):
        d = self.D

        e = 0.0
        title = Text("Riemann rules side by side", font_size=36, color=GOLD).to_edge(UP, buff=0.28)
        self.play(Write(title), run_time=0.85)
        e += 0.85
        self.seg_done(0, d, e, title)

        e = 0.0
        axL, gL = self.mini_axes()
        axR, gR = self.mini_axes()
        axM, gM = self.mini_axes()
        axT, gT = self.mini_axes()
        pL, pR, pM, pT = VGroup(axL, gL), VGroup(axR, gR), VGroup(axM, gM), VGroup(axT, gT)
        row = VGroup(pL, pR, pM, pT).arrange(RIGHT, buff=0.35).shift(DOWN * 0.15)
        self.play(Create(axL), Create(axR), Create(axM), Create(axT), run_time=0.85)
        e += 0.85
        self.play(Create(gL), Create(gR), Create(gM), Create(gT), run_time=0.9)
        e += 0.9
        self.seg_done(1, d, e)

        e = 0.0
        rl = self.rects(axL, "left")
        self.play(FadeIn(rl), run_time=0.85)
        e += 0.85
        lab = Text("Left endpoints", font_size=22, color=WHITE).next_to(axL, DOWN, buff=0.15)
        self.play(Write(lab), run_time=0.65)
        e += 0.65
        self.seg_done(2, d, e, lab)

        e = 0.0
        rr = self.rects(axR, "right")
        self.play(FadeIn(rr), run_time=0.85)
        e += 0.85
        lab2 = Text("Right endpoints", font_size=22, color=WHITE).next_to(axR, DOWN, buff=0.15)
        self.play(Write(lab2), run_time=0.65)
        e += 0.65
        self.seg_done(3, d, e, lab2)

        e = 0.0
        rm = self.rects(axM, "mid")
        self.play(FadeIn(rm), run_time=0.85)
        e += 0.85
        lab3 = Text("Midpoints", font_size=22, color=WHITE).next_to(axM, DOWN, buff=0.15)
        self.play(Write(lab3), run_time=0.65)
        e += 0.65
        self.seg_done(4, d, e, lab3)

        e = 0.0
        rt = self.rects(axT, "trap")
        self.play(FadeIn(rt), run_time=0.85)
        e += 0.85
        lab4 = Text("Trapezoids", font_size=22, color=WHITE).next_to(axT, DOWN, buff=0.15)
        self.play(Write(lab4), run_time=0.65)
        e += 0.65
        self.seg_done(5, d, e, lab4)

        e = 0.0
        cap = Text("Same curve, different tops on identical subintervals", font_size=24, color=TEAL).move_to(UP * 2.25)
        self.play(Write(cap), run_time=0.9)
        e += 0.9
        self.play(Indicate(row, scale_factor=1.02), run_time=0.8)
        e += 0.8
        self.seg_done(6, d, e, cap)

        e = 0.0
        lim = Text("Refining partitions drives all sums to the integral", font_size=24, color=WHITE).to_edge(DOWN, buff=0.32)
        self.play(Write(lim), run_time=0.85)
        e += 0.85
        self.seg_done(7, d, e, lim)

        e = 0.0
        cmp = Text("Midpoints and trapezoids often hug smooth curves well", font_size=24, color=YELLOW).move_to(UP * 2.2)
        self.play(Write(cmp), run_time=0.85)
        e += 0.85
        self.seg_done(8, d, e, cmp)

        e = 0.0
        fin = Text("Four panels compare how sample choices bias area estimates.", font_size=26, color=GOLD).move_to(DOWN * 2.35)
        self.play(FadeIn(fin), run_time=0.85)
        e += 0.85
        self.play(Indicate(VGroup(rl, rr, rm, rt), scale_factor=1.03), run_time=0.85)
        e += 0.85
        self.seg_done(9, d, e, fin)
        self.wait(0.5)
