from manim import *
import numpy as np


class GenScene258(Scene):
    def construct(self):
        D = [6.72, 7.99, 6.0, 7.58, 6.86, 6.45, 6.72, 7.03] * 8
        title = Text("Triangle inequality theorem", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)

        rule = MathTex(r"a+b>c,\; b+c>a,\; a+c>b", font_size=30).next_to(title, DOWN, buff=0.4)
        rt = 0.9
        self.play(Write(rule), run_time=rt)
        self.wait(D[1] - rt)

        ok = Text("Valid: 3, 4, 5  →  3+4 > 5", font_size=24, color=GREEN)
        tri_ok = Polygon([-1.5, -0.8, 0], [1.2, -0.8, 0], [-0.4, 1.0, 0], color=GREEN, stroke_width=4)
        g1 = VGroup(ok, tri_ok).arrange(DOWN, buff=0.45).shift(DOWN * 0.2)
        rt = 1.2
        self.play(FadeOut(rule), FadeIn(g1), run_time=rt)
        self.wait(D[2] - rt)

        bad = Text("Invalid: 1, 2, 5  →  1+2 ≯ 5", font_size=24, color=RED)
        a1, a2 = np.array([-2.0, -1.0, 0]), np.array([-0.3, -1.0, 0])
        seg1 = Line(a1, a2, color=RED, stroke_width=6)
        seg2 = Line(a2, a2 + 1.7 * RIGHT, color=RED, stroke_width=6)
        gap = Text("cannot close", font_size=22, color=RED).next_to(seg2, UP)
        g2 = VGroup(bad, VGroup(seg1, seg2, gap).arrange(DOWN, buff=0.3)).arrange(DOWN, buff=0.4)
        g2.shift(DOWN * 0.15)
        rt = 1.1
        self.play(FadeOut(g1), FadeIn(g2), run_time=rt)
        self.wait(D[3] - rt)

        explain = Text("Short sides never meet the third endpoint", font_size=22).next_to(title, DOWN, buff=0.35)
        rt = 0.85
        self.play(FadeOut(g2), Write(explain), run_time=rt)
        self.wait(D[4] - rt)

        sym = MathTex(r"\text{Need } \max(a,b,c) < \text{sum of other two}", font_size=24).shift(DOWN * 0.5)
        rt = 1.0
        self.play(FadeOut(explain), Write(sym), run_time=rt)
        self.wait(D[5] - rt)

        use = Text("Quick test: sort sides, compare largest to sum of smaller two", font_size=22)
        rt = 0.95
        self.play(FadeOut(sym), Write(use), run_time=rt)
        self.wait(D[6] - rt)

        self.play(FadeOut(use), FadeOut(title))
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text("Sum of any two sides must exceed the third — or no triangle exists", font_size=22)
        rt = 1.0
        self.play(Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
