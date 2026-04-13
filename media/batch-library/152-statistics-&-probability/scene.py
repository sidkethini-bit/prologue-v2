from manim import *
import numpy as np


class ExpectedValueScene(Scene):
    D = [8.0, 7.33, 7.17, 6.95, 7.33, 7.03, 6.8, 6.58, 7.25, 6.42]

    def construct(self):
        d = self.D
        nl = NumberLine(x_range=[0, 8, 1], length=9, include_numbers=True, font_size=22).shift(DOWN * 0.35)
        xs = np.array([1.0, 3.0, 6.0])
        ps = np.array([0.25, 0.35, 0.4])
        ev = float(np.sum(xs * ps))
        dots = VGroup()
        for x, p in zip(xs, ps):
            r = 0.09 + 0.35 * float(p)
            dots.add(Dot(nl.n2p(x), radius=r, color=interpolate_color(BLUE, RED, float(p) / 0.45)))

        t0 = Text("Expected value = balance point", font_size=38, color=GOLD).to_edge(UP, buff=0.3)
        self.play(Write(t0), run_time=0.9)
        self.wait(max(0.0, d[0] - 0.9))

        self.play(Create(nl), run_time=0.85)
        self.wait(max(0.0, d[1] - 0.85))

        self.play(FadeIn(dots), run_time=0.9)
        self.wait(max(0.0, d[2] - 0.9))

        c = MathTex(r"\sum x\,P(X=x)", font_size=36, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(Write(c), run_time=0.85)
        self.wait(max(0.0, d[3] - 0.85))
        self.play(FadeOut(c), run_time=0.5)

        tri = Polygon(
            nl.n2p(ev) + LEFT * 0.15 + DOWN * 0.5,
            nl.n2p(ev) + RIGHT * 0.15 + DOWN * 0.5,
            nl.n2p(ev) + DOWN * 0.85,
            color=GREEN, fill_opacity=0.5, stroke_width=2,
        )
        evl = MathTex(r"E[X]", font_size=32, color=GREEN).next_to(tri, DOWN, buff=0.08)
        self.play(FadeIn(tri), FadeIn(evl), run_time=0.8)
        self.wait(max(0.0, d[4] - 0.8))

        skew = Text("More mass on one side shifts the pivot", font_size=26, color=ORANGE).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(skew), run_time=0.7)
        self.wait(max(0.0, d[5] - 0.7))
        self.play(FadeOut(skew), run_time=0.5)

        fair = Text("Symmetric laws put E[X] dead center", font_size=26, color=TEAL).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(fair), run_time=0.68)
        self.wait(max(0.0, d[6] - 0.68))
        self.play(FadeOut(fair), run_time=0.5)

        sk2 = Text("Skew pulls the mean toward the heavy tail", font_size=24, color=WHITE).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(sk2), run_time=0.72)
        self.wait(max(0.0, d[7] - 0.72))
        self.play(FadeOut(sk2), run_time=0.5)

        ll = Text("Long-run average of draws ≈ E[X]", font_size=26, color=MAROON_B).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(ll), run_time=0.7)
        self.wait(max(0.0, d[8] - 0.7))
        self.play(FadeOut(ll), run_time=0.5)

        fin = Text("Same number: weighted sum or center of mass", font_size=24, color=GOLD).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(fin), run_time=0.8)
        self.wait(max(0.0, d[9] - 0.8))

        self.play(FadeOut(t0), FadeOut(nl), FadeOut(dots), FadeOut(tri), FadeOut(evl), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
