from manim import *
import numpy as np
from math import comb


class BinomialBarScene(Scene):
    D = [8.28, 6.31, 7.75, 6.14, 5.5, 5.81, 5.93, 6.72, 7.82, 6.36]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        n, p = 4, 0.5
        probs = [comb(n, k) * (p**k) * ((1 - p) ** (n - k)) for k in range(n + 1)]
        max_p = max(probs)
        x_step = 1.5
        x0 = -3.0
        base_y = -2.2
        bar_w = 0.85
        scale_h = 5.5

        def bar_at(k):
            h = (probs[k] / max_p) * scale_h
            r = Rectangle(
                width=bar_w,
                height=max(h, 0.05),
                fill_color=BLUE,
                fill_opacity=0.75,
                stroke_color=WHITE,
                stroke_width=2,
            )
            r.move_to([x0 + k * x_step, base_y + h / 2, 0])
            return r

        e = 0.0
        t0 = Text("Binomial PMF: four fair coin flips", font_size=36, color=GOLD).to_edge(UP, buff=0.25)
        self.play(Write(t0), run_time=0.75)
        e += 0.75
        self.wseg(0, e)

        e = 0.0
        ax = Axes(
            x_range=[-0.5, 4.5, 1],
            y_range=[0, max_p * 1.1, 0.05],
            x_length=8,
            y_length=3.2,
            axis_config={"include_tip": False, "font_size": 24},
        ).shift(DOWN * 0.15)
        labs = VGroup(*[Text(str(k), font_size=28).next_to(ax.c2p(k, 0), DOWN, buff=0.15) for k in range(5)])
        self.play(Create(ax), Write(labs), run_time=1.0)
        e += 1.0
        self.wseg(1, e)

        e = 0.0
        hint = Text("k = number of heads", font_size=28, color=TEAL).next_to(ax, DOWN, buff=0.55)
        self.play(FadeIn(hint), run_time=0.6)
        e += 0.6
        self.wseg(2, e)

        e = 0.0
        self.play(FadeOut(hint), run_time=0.5)
        e += 0.5
        b0 = bar_at(0)
        self.play(GrowFromCenter(b0), run_time=0.65)
        e += 0.65
        self.wseg(3, e)

        e = 0.0
        b1 = bar_at(1)
        self.play(GrowFromCenter(b1), run_time=0.65)
        e += 0.65
        self.wseg(4, e)

        e = 0.0
        b2 = bar_at(2)
        self.play(GrowFromCenter(b2), run_time=0.7)
        e += 0.7
        self.wseg(5, e)

        e = 0.0
        b3 = bar_at(3)
        b4 = bar_at(4)
        self.play(GrowFromCenter(b3), GrowFromCenter(b4), run_time=0.85)
        e += 0.85
        self.wseg(6, e)

        e = 0.0
        sym = Text("Symmetric when p = ½", font_size=30, color=YELLOW).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(sym), run_time=0.65)
        e += 0.65
        self.wseg(7, e)

        e = 0.0
        f = MathTex(r"P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}", font_size=32).to_edge(DOWN, buff=0.22)
        self.play(ReplacementTransform(sym, f), run_time=0.85)
        e += 0.85
        self.wseg(8, e)

        e = 0.0
        fin = Text("Full probability mass for heads in 4 flips", font_size=28, color=GREEN).move_to(f)
        self.play(Transform(f, fin), run_time=0.75)
        e += 0.75
        self.wseg(9, e)

        grp = VGroup(t0, ax, labs, b0, b1, b2, b3, b4, f)
        self.play(FadeOut(grp), run_time=0.55)
        self.wait(0.5)
