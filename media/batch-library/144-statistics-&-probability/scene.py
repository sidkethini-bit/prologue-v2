from manim import *
import numpy as np


class ZScoreScene(Scene):
    D = [6.8, 5.38, 7.55, 8.22, 6.58, 7.7, 7.62, 5.9, 6.95, 6.8]

    def construct(self):
        d = self.D
        nl = NumberLine(x_range=[-3.5, 3.5, 1], length=10, include_numbers=True, font_size=24).shift(DOWN * 0.4)
        mu = 0.0
        sig = 1.0
        x_pt = 1.3

        t0 = Text("Z-score: distance in σ units", font_size=40, color=BLUE).to_edge(UP, buff=0.32)
        self.play(Write(t0), run_time=0.95)
        self.wait(max(0.0, d[0] - 0.95))

        self.play(Create(nl), run_time=0.9)
        self.wait(max(0.0, d[1] - 0.9))

        dmu = Dot(nl.n2p(mu), color=RED, radius=0.12)
        lmu = MathTex(r"\mu", font_size=32, color=RED).next_to(dmu, UP, buff=0.15)
        self.play(FadeIn(dmu), FadeIn(lmu), run_time=0.65)
        self.wait(max(0.0, d[2] - 0.65))

        d1l = Dot(nl.n2p(mu - sig), color=TEAL, radius=0.09)
        d1r = Dot(nl.n2p(mu + sig), color=TEAL, radius=0.09)
        b1 = Brace(Line(d1l.get_center(), d1r.get_center()), DOWN, buff=0.12)
        t1 = Text("1σ", font_size=28, color=TEAL).next_to(b1, DOWN, buff=0.08)
        self.play(FadeIn(d1l), FadeIn(d1r), Create(b1), FadeIn(t1), run_time=1.0)
        self.wait(max(0.0, d[3] - 1.0))

        d2l = Dot(nl.n2p(mu - 2 * sig), color=GREEN, radius=0.08)
        d2r = Dot(nl.n2p(mu + 2 * sig), color=GREEN, radius=0.08)
        self.play(FadeIn(d2l), FadeIn(d2r), run_time=0.7)
        self.wait(max(0.0, d[4] - 0.7))

        self.play(FadeOut(b1), FadeOut(t1), run_time=0.5)
        dx = Dot(nl.n2p(x_pt), color=YELLOW, radius=0.11)
        self.play(FadeIn(dx), run_time=0.55)
        self.wait(max(0.0, d[5] - 0.5))

        raw = MathTex(r"x-\mu", font_size=36, color=YELLOW).next_to(dx, UP, buff=0.35)
        self.play(Write(raw), run_time=0.75)
        self.wait(max(0.0, d[6] - 0.75))
        self.play(FadeOut(raw), run_time=0.5)

        zform = MathTex(r"z=\frac{x-\mu}{\sigma}", font_size=38, color=MAROON_B).to_edge(DOWN, buff=0.35)
        self.play(Write(zform), run_time=1.0)
        self.wait(max(0.0, d[7] - 1.0))
        self.play(FadeOut(zform), run_time=0.5)

        sgn = Text("z>0 above mean; z<0 below", font_size=26, color=WHITE).to_edge(DOWN, buff=0.32)
        self.play(FadeIn(sgn), run_time=0.7)
        self.wait(max(0.0, d[8] - 0.7))
        self.play(FadeOut(sgn), run_time=0.5)

        fin = Text("Standardizing compares different scales on one ruler", font_size=24, color=GOLD).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(fin), run_time=0.85)
        self.wait(max(0.0, d[9] - 0.85))

        self.play(
            FadeOut(t0), FadeOut(nl), FadeOut(dmu), FadeOut(lmu), FadeOut(d1l), FadeOut(d1r),
            FadeOut(d2l), FadeOut(d2r), FadeOut(dx), FadeOut(fin),
            run_time=0.5,
        )
        self.wait(0.5)
