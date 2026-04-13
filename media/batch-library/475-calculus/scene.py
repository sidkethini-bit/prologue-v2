from manim import *
import numpy as np


class FundamentalTheoremConstructiveScene(Scene):
    D = [6.34, 6.03, 6.46, 6.34, 8.19, 8.09, 7.47, 6.34, 7.71, 6.50]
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

    def area_poly(self, ax, graph, x0, x1, n=24):
        xs = np.linspace(x0, x1, n)
        pts = [ax.c2p(x0, 0)]
        for x in xs:
            y = 0.35 * x + 0.25
            pts.append(ax.c2p(x, y))
        pts.append(ax.c2p(x1, 0))
        return Polygon(*pts, color=BLUE, fill_opacity=0.45, stroke_width=0)

    def construct(self):
        d = self.D
        ax = Axes(x_range=[0, 3.5, 1], y_range=[0, 2.2, 0.5], x_length=7.0, y_length=3.0, axis_config={"include_numbers": True, "font_size": 22})
        ax.shift(DOWN * 0.35)
        f = lambda x: 0.35 * x + 0.25
        graph = ax.plot(f, x_range=[0.05, 3.2], color=YELLOW, stroke_width=3)

        e = 0.0
        title = Text("FTC: area accumulation and slope", font_size=34, color=GOLD).to_edge(UP, buff=0.28)
        self.play(Write(title), run_time=0.85)
        e += 0.85
        self.seg_done(0, d, e, title)

        e = 0.0
        self.play(Create(ax), Create(graph), run_time=1.0)
        e += 1.0
        fl = MathTex(r"f(t)", font_size=34, color=YELLOW).next_to(ax, UR, buff=0.05)
        self.play(Write(fl), run_time=0.75)
        e += 0.75
        self.seg_done(1, d, e, fl)

        e = 0.0
        a_mark = MathTex(r"a", font_size=32, color=WHITE).next_to(ax.c2p(0.35, 0), DOWN, buff=0.2)
        self.play(FadeIn(a_mark), run_time=0.6)
        e += 0.6
        cap = Text("Fix starting point a on the t-axis", font_size=26, color=WHITE).to_edge(DOWN, buff=0.32)
        self.play(Write(cap), run_time=0.8)
        e += 0.8
        self.seg_done(2, d, e, cap)

        e = 0.0
        x_track = ValueTracker(0.9)
        area = always_redraw(lambda: self.area_poly(ax, graph, 0.35, x_track.get_value()))
        self.play(FadeIn(area), run_time=0.7)
        e += 0.7
        self.play(x_track.animate.set_value(1.8), run_time=1.2)
        e += 1.2
        cap2 = Text("F of x is the area from a to x", font_size=26, color=BLUE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap2), run_time=0.8)
        e += 0.8
        self.seg_done(3, d, e, cap2)

        e = 0.0
        self.play(x_track.animate.set_value(2.55), run_time=1.1)
        e += 1.1
        cap3 = Text("Increasing x sweeps more area", font_size=28, color=WHITE).move_to(UP * 2.35)
        self.play(Write(cap3), run_time=0.8)
        e += 0.8
        self.seg_done(4, d, e, cap3)

        e = 0.0
        xv = 1.75
        strip = Polygon(ax.c2p(xv, 0), ax.c2p(xv, f(xv)), ax.c2p(xv + 0.45, f(xv)), ax.c2p(xv + 0.45, 0), color=GREEN, fill_opacity=0.5, stroke_width=2)
        self.play(FadeIn(strip), run_time=0.7)
        e += 0.7
        approx = Text("Small Δx adds ≈ height × Δx", font_size=26, color=GREEN).to_edge(DOWN, buff=0.32)
        self.play(Write(approx), run_time=0.85)
        e += 0.85
        self.seg_done(5, d, e, strip, approx)

        e = 0.0
        eq = MathTex(r"\dfrac{F(x+h)-F(x)}{h} \approx f(x)", font_size=30, color=GOLD).move_to(UP * 2.25)
        self.play(Write(eq), run_time=1.0)
        e += 1.0
        self.play(Indicate(graph, scale_factor=1.02), run_time=0.85)
        e += 0.85
        self.seg_done(6, d, e, eq)

        e = 0.0
        res = MathTex(r"F'(x) = f(x)", font_size=40, color=GOLD).move_to(DOWN * 2.45)
        self.play(Write(res), run_time=0.9)
        e += 0.9
        self.seg_done(7, d, e, res)

        e = 0.0
        bridge = Text("Antiderivatives and definite integrals align", font_size=26, color=TEAL).move_to(UP * 2.15)
        self.play(Write(bridge), run_time=0.85)
        e += 0.85
        self.seg_done(8, d, e, bridge)

        e = 0.0
        fin = Text("Build F by area; its derivative recovers f.", font_size=28, color=WHITE).move_to(ORIGIN + UP * 0.15)
        self.play(FadeIn(fin), run_time=0.85)
        e += 0.85
        self.play(Indicate(area, scale_factor=1.02), run_time=0.8)
        e += 0.8
        self.seg_done(9, d, e, fin)
        self.wait(0.5)
