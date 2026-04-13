from manim import *
import numpy as np


class TypeOneTwoErrorScene(Scene):
    D = [6.480, 6.024, 6.504, 6.528, 6.648, 6.648, 6.408, 6.648, 6.744, 6.504]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def gauss(self, x, mu, sig):
        return (1.0 / (sig * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu) / sig) ** 2)

    def tail_poly(self, ax, fn, x0, x1, n=36):
        xs = np.linspace(x0, x1, n)
        pts = [ax.c2p(x0, 0)]
        for xv in xs:
            pts.append(ax.c2p(xv, fn(xv)))
        pts.append(ax.c2p(x1, 0))
        return Polygon(*pts, fill_opacity=0.5, stroke_width=0)

    def construct(self):
        ax = Axes(
            x_range=[-4, 6, 1],
            y_range=[0, 0.55, 0.1],
            x_length=10,
            y_length=3.0,
            axis_config={"include_tip": True, "stroke_width": 2},
        ).shift(DOWN * 0.2)

        mu0, mu1, sig = 0.0, 1.8, 1.0
        f0 = lambda x: self.gauss(x, mu0, sig)
        f1 = lambda x: self.gauss(x, mu1, sig)
        cutoff = 2.2

        e = 0.0
        t0 = Text("Null vs alternative distributions", font_size=32, color=GOLD).to_edge(UP, buff=0.2)
        self.play(Write(t0), run_time=0.65)
        e += 0.65
        self.wseg(0, e)

        e = 0.0
        c0 = ax.plot(f0, x_range=[-4, 6], color=BLUE, stroke_width=3)
        self.play(Create(ax), run_time=0.7)
        e += 0.7
        self.play(Create(c0), run_time=0.75)
        e += 0.75
        self.wseg(1, e)

        e = 0.0
        c1 = ax.plot(f1, x_range=[-4, 6], color=RED, stroke_width=3)
        self.play(Create(c1), run_time=0.8)
        e += 0.8
        self.wseg(2, e)

        e = 0.0
        vline = DashedLine(ax.c2p(cutoff, 0), ax.c2p(cutoff, 0.52), color=YELLOW, stroke_width=3)
        self.play(Create(vline), run_time=0.6)
        e += 0.6
        rcap = Text("Reject null if statistic lands here →", font_size=24, color=YELLOW).next_to(ax, UP, buff=0.05).shift(RIGHT * 1.8)
        self.play(Write(rcap), run_time=0.65)
        e += 0.65
        self.wseg(3, e)

        e = 0.0
        tail = self.tail_poly(ax, f0, cutoff, 5.8)
        tail.set_fill(RED, opacity=0.55)
        self.play(FadeIn(tail), run_time=0.7)
        e += 0.7
        t1 = Text("Type I: false positive (null true)", font_size=24, color=RED).to_edge(DOWN, buff=0.2)
        self.play(Write(t1), run_time=0.65)
        e += 0.65
        self.wseg(4, e)

        e = 0.0
        siglab = MathTex(r"\alpha", font_size=36, color=RED).next_to(tail, RIGHT, buff=0.15)
        self.play(Write(siglab), run_time=0.6)
        e += 0.6
        self.wseg(5, e)

        e = 0.0
        self.play(FadeOut(siglab), run_time=0.5)
        e += 0.5
        t2 = Text("Type II: false negative (alt true)", font_size=24, color=ORANGE).move_to(t1)
        self.play(Transform(t1, t2), run_time=0.65)
        e += 0.65
        self.wseg(6, e)

        e = 0.0
        miss = self.tail_poly(ax, f1, -3.5, cutoff)
        miss.set_fill(ORANGE, opacity=0.45)
        self.play(FadeIn(miss), run_time=0.75)
        e += 0.75
        self.play(Indicate(miss, scale_factor=1.04), run_time=0.65)
        e += 0.65
        self.wseg(7, e)

        e = 0.0
        note = Text("More overlap → higher Type II risk at fixed cutoff", font_size=24, color=WHITE).to_edge(DOWN, buff=0.15)
        self.play(ReplacementTransform(t1, note), FadeOut(miss), FadeOut(tail), run_time=0.7)
        e += 0.7
        self.wseg(8, e)

        e = 0.0
        fin = Text("Balance α (Type I) vs power (1 − Type II)", font_size=26, color=GOLD).move_to(note)
        self.play(Transform(note, fin), run_time=0.65)
        e += 0.65
        self.play(Indicate(VGroup(c0, c1), scale_factor=1.02), run_time=0.65)
        e += 0.65
        self.wseg(9, e)
        self.wait(0.5)
