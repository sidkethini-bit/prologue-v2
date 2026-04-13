from manim import *
import numpy as np


class GenScene29(Scene):
    def construct(self):
        D = [7.36, 6.72, 7.94, 6.67, 8.95, 5.68, 8.04, 8.01] * 8
        i = 0
        title = Text("Circle Area via Rearranging Slices", font_size=28, color=GOLD).to_edge(UP)
        rt = 1.0
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        R, n = 1.15, 10
        circ = Circle(radius=R, color=BLUE, stroke_width=2)
        segs = VGroup()
        for k in range(n):
            a0, a1 = TAU * k / n, TAU * (k + 1) / n
            arc = Arc(R, a0, a1 - a0, arc_center=ORIGIN, color=BLUE, stroke_width=2)
            segs.add(VGroup(arc, Line(ORIGIN, R * np.array([np.cos(a0), np.sin(a0), 0])), Line(ORIGIN, R * np.array([np.cos(a1), np.sin(a1), 0]))))
        main = VGroup(circ, segs).shift(LEFT * 0.1)
        cap = Text("Cut the circle into equal wedges", font_size=22).shift(DOWN * 1.85)
        rt = 1.6
        self.play(Create(circ), run_time=0.8)
        self.play(LaggedStart(*[Create(s) for s in segs], lag_ratio=0.06), FadeIn(cap), run_time=rt - 0.8)
        self.wait(D[i] - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), FadeOut(cap), run_time=rt)
        r0 = rt
        row = VGroup()
        w = 2 * PI * R / n * 0.52
        h = R * 0.95
        x0 = -n * w / 2 * 0.52 + LEFT[0] * 0
        base = 0.0
        for k in range(n):
            flip = 1 if k % 2 == 0 else -1
            rect = Rectangle(width=w * 0.52, height=h * 0.22, fill_color=BLUE, fill_opacity=0.35, stroke_color=BLUE).shift(RIGHT * (base + k * w * 0.52 * 0.5) + UP * flip * 0.12)
            row.add(rect)
        row.move_to(ORIGIN)
        cap2 = Text("Alternate tips up and down → jagged parallelogram", font_size=22).shift(DOWN * 1.85)
        main = VGroup(row, cap2)
        rt = 1.5
        self.play(LaggedStart(*[FadeIn(r) for r in row], lag_ratio=0.05), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        n2, w2 = 20, 0.11
        row2 = VGroup(*[Rectangle(width=w2, height=0.45, fill_color=TEAL, fill_opacity=0.35, stroke_color=TEAL).shift(RIGHT * (j - n2 / 2) * w2 * 0.9) for j in range(n2)])
        cap3 = Text("More slices → outline approaches a rectangle", font_size=22).shift(DOWN * 1.85)
        main = VGroup(row2, cap3)
        rt = 1.35
        self.play(LaggedStart(*[FadeIn(r) for r in row2], lag_ratio=0.02), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        W, H = PI * R * 1.05, R * 1.05
        rect = Rectangle(width=W, height=H, fill_color=GREEN, fill_opacity=0.25, stroke_color=GREEN, stroke_width=2)
        lbl = VGroup(MathTex(r"\pi r", font_size=26).next_to(rect, DOWN, buff=0.12), MathTex("r", font_size=26).next_to(rect, LEFT, buff=0.12))
        main = VGroup(rect, lbl)
        rt = 1.3
        self.play(FadeIn(rect), Write(lbl), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        f = MathTex(r"A = (\pi r)\cdot r = \pi r^2", font_size=30).shift(UP * 0.15)
        main = VGroup(f)
        rt = 1.2
        self.play(Write(f), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        t = Text("Width → half the circumference πr; height → radius r", font_size=22).shift(UP * 0.35)
        t2 = Text("Same area — rearrangement preserves total area", font_size=22).next_to(t, DOWN, buff=0.22)
        main = VGroup(t, t2)
        rt = 1.15
        self.play(FadeIn(t), FadeIn(t2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.5
        self.play(FadeOut(VGroup(title, main)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text("Slicing a circle and interleaving wedges approaches a rectangle\nwith width πr and height r, so area is πr².", font_size=22).next_to(kt, DOWN, buff=0.3)
        rt = 1.05
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
