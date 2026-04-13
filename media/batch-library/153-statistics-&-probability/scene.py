from manim import *
import numpy as np


class StandardDeviationScene(Scene):
    D = [6.88, 6.65, 7.7, 6.5, 6.12, 8.0, 7.4, 7.33, 8.68, 7.17]

    def construct(self):
        d = self.D
        vals = np.array([1.0, 2.0, 3.0, 5.0, 9.0])
        mu = float(np.mean(vals))
        nl = NumberLine(x_range=[0, 10, 1], length=9, include_numbers=True, font_size=22).shift(DOWN * 0.45)
        dots = VGroup(*[Dot(nl.n2p(float(v)), radius=0.09, color=BLUE) for v in vals])
        m = Dot(nl.n2p(mu), color=RED, radius=0.12)
        ml = MathTex(r"\bar x", font_size=30, color=RED).next_to(m, UP, buff=0.18)

        t0 = Text("Standard deviation from squared distances", font_size=34, color=BLUE).to_edge(UP, buff=0.28)
        self.play(Write(t0), run_time=0.9)
        self.wait(max(0.0, d[0] - 0.9))

        self.play(Create(nl), FadeIn(dots), run_time=1.0)
        self.wait(max(0.0, d[1] - 1.0))

        self.play(FadeIn(m), FadeIn(ml), run_time=0.65)
        self.wait(max(0.0, d[2] - 0.65))

        segs = VGroup()
        for v in vals:
            p0 = nl.n2p(float(v))
            p1 = nl.n2p(mu)
            segs.add(DashedLine(p0, p1, color=ORANGE, stroke_width=2))
        for s in segs:
            self.play(Create(s), run_time=0.28)
        self.wait(max(0.0, d[3] - len(vals) * 0.28))

        sq = MathTex(r"(x_i-\bar x)^2", font_size=32, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(Write(sq), run_time=0.8)
        self.wait(max(0.0, d[4] - 0.8))
        self.play(FadeOut(sq), run_time=0.5)

        var = MathTex(r"s^2=\frac1n\sum(x_i-\bar x)^2", font_size=30, color=GREEN).to_edge(DOWN, buff=0.32)
        self.play(Write(var), run_time=0.95)
        self.wait(max(0.0, d[5] - 0.95))
        self.play(FadeOut(var), run_time=0.5)

        sig = MathTex(r"s=\sqrt{s^2}", font_size=36, color=MAROON_B).to_edge(DOWN, buff=0.35)
        self.play(Write(sig), run_time=0.8)
        self.wait(max(0.0, d[6] - 0.8))
        self.play(FadeOut(sig), run_time=0.5)

        vis = Text("σ (or s) ≈ typical distance after the square root", font_size=24, color=TEAL).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(vis), run_time=0.75)
        self.wait(max(0.0, d[7] - 0.75))
        self.play(FadeOut(vis), run_time=0.5)

        wide = Text("Wider spread ⇒ larger s with the same mean", font_size=24, color=WHITE).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(wide), run_time=0.72)
        self.wait(max(0.0, d[8] - 0.72))
        self.play(FadeOut(wide), run_time=0.5)

        fin = Text("Mean locates center; SD locates scale", font_size=28, color=GOLD).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(fin), run_time=0.75)
        self.wait(max(0.0, d[9] - 0.75))

        self.play(FadeOut(t0), FadeOut(nl), FadeOut(dots), FadeOut(m), FadeOut(ml), FadeOut(segs), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
