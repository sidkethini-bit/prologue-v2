from manim import *
import numpy as np


class GenScene96(Scene):
    def construct(self):
        D = [7.36, 6.74, 6.67, 6.88, 7.03, 6.33, 7.75, 6.98] * 8
        i = 0
        title = Text("Tessellations of the Plane", font_size=28, color=GOLD).to_edge(UP)
        rt = 1.0
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        cols = [RED, BLUE, GREEN, TEAL, MAROON, GOLD]
        tri_g = VGroup()
        h = 0.42
        w = h * np.sqrt(3) / 2
        for row in range(-2, 3):
            off = 0.5 * w * row
            for col in range(-3, 4):
                cx = col * w + off
                cy = row * 1.5 * h
                p = RegularPolygon(n=3, radius=h, stroke_width=2, color=WHITE, fill_opacity=0.55, fill_color=cols[(row + col) % len(cols)]).shift(RIGHT * cx + UP * cy)
                p.rotate(PI / 2)
                tri_g.add(p)
        cap = Text("Equilateral triangles tile the plane edge-to-edge", font_size=22).shift(DOWN * 1.95)
        main = VGroup(tri_g, cap)
        rt = 1.55
        self.play(LaggedStart(*[FadeIn(t) for t in tri_g], lag_ratio=0.03), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        sq_g = VGroup()
        s = 0.48
        for row in range(-2, 3):
            for col in range(-3, 4):
                sq = Square(side_length=s, stroke_width=2, color=WHITE, fill_opacity=0.55, fill_color=cols[(row + col + 1) % len(cols)]).shift(RIGHT * col * s + UP * row * s)
                sq_g.add(sq)
        cap = Text("Square grid: four squares meet at each vertex (4×90°)", font_size=22).shift(DOWN * 1.95)
        main = VGroup(sq_g, cap)
        rt = 1.5
        self.play(LaggedStart(*[FadeIn(q) for q in sq_g], lag_ratio=0.03), FadeIn(cap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        hx = VGroup()
        R6 = 0.28
        dx = 1.5 * R6
        dy = np.sqrt(3) * R6
        for row in range(-2, 3):
            for col in range(-3, 4):
                cx = col * dx * 2 + (row % 2) * dx
                cy = row * dy
                hpg = RegularPolygon(n=6, radius=R6, stroke_width=2, color=WHITE, fill_opacity=0.55, fill_color=cols[(row + 2 * col) % len(cols)]).shift(RIGHT * cx + UP * cy)
                hx.add(hpg)
        cap = Text("Regular hexagons tile with three meeting at each vertex", font_size=22).shift(DOWN * 1.95)
        main = VGroup(hx, cap)
        rt = 1.55
        self.play(LaggedStart(*[FadeIn(h) for h in hx], lag_ratio=0.02), FadeIn(cap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        t = Text("Only triangles, squares, and hexagons tile the plane regularly", font_size=22).shift(UP * 0.05)
        main = VGroup(t)
        rt = 1.05
        self.play(FadeIn(t), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        f = MathTex(r"60^\circ\times 3=180^\circ,\ 90^\circ\times 4=180^\circ,\ 120^\circ\times 3=180^\circ", font_size=22).shift(UP * 0.15)
        main = VGroup(f)
        rt = 1.2
        self.play(Write(f), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        t2 = Text("Distinct colors highlight neighbors; honeycombs and tiles use the same idea", font_size=22).shift(UP * 0.05)
        main = VGroup(t2)
        rt = 1.1
        self.play(FadeIn(t2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.5
        self.play(FadeOut(VGroup(title, main)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text("Regular tilings repeat one polygon with no gaps or overlaps.\nOnly equilateral triangles, squares, and regular hexagons work.", font_size=22).next_to(kt, DOWN, buff=0.28)
        rt = 1.05
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
