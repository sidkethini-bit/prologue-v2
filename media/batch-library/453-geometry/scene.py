from manim import *
import numpy as np


class GenScene453(Scene):
    def construct(self):
        D = [6.52, 6.5, 5.49, 6.12, 6.02, 6.72, 5.92, 6.26] * 8
        title = Text("Circle Area via Ring Unwinding", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)

        O = LEFT * 1.0
        rings = VGroup()
        for k in range(1, 6):
            r = 0.22 * k
            rings.add(Circle(radius=r, color=BLUE, stroke_width=2).move_to(O))
        cap = Text("Concentric rings inside radius r", font_size=22).move_to(DOWN * 2.35)
        rt = 1.05
        self.play(*[Create(c) for c in rings], Write(cap), run_time=rt)
        self.wait(D[1] - rt)

        rects = VGroup()
        base = DOWN * 1.2 + RIGHT * 0.8
        for i in range(5):
            w = 0.35 + i * 0.12
            r0 = Rectangle(width=w, height=0.12, color=TEAL).move_to(base + UP * (0.12 * i + 0.06))
            rects.add(r0)
        cap2 = Text("Unwind rings into thin strips (wider outside)", font_size=22).move_to(DOWN * 2.35)
        rt = 1.0
        self.play(FadeOut(rings), FadeOut(cap), *[FadeIn(r) for r in rects], Write(cap2), run_time=rt)
        self.wait(D[2] - rt)

        stack = Text("Stack strips: jagged hypotenuse approximates a triangle", font_size=22).move_to(UP * 0.15)
        rt = 0.9
        self.play(FadeOut(rects), FadeOut(cap2), Write(stack), run_time=rt)
        self.wait(D[3] - rt)

        tri = Polygon(LEFT * 2.5 + DOWN * 1.2, RIGHT * 2.5 + DOWN * 1.2, UP * 1.3 + RIGHT * 0.2, color=YELLOW)
        btxt = Text("Base ~ circumference 2 pi r", font_size=22).next_to(tri, DOWN, buff=0.25)
        htxt = Text("Height ~ radius r", font_size=22).move_to(RIGHT * 2.85 + UP * 0.1)
        rt = 1.05
        self.play(FadeOut(stack), Create(tri), Write(btxt), Write(htxt), run_time=rt)
        self.wait(D[4] - rt)

        a1 = Text("Area ~ one half base times height", font_size=22).move_to(UP * 0.2)
        a2 = Text("~ one half (2 pi r) (r)", font_size=22).next_to(a1, DOWN, buff=0.35)
        rt = 0.95
        self.play(FadeOut(tri), FadeOut(btxt), FadeOut(htxt), Write(a1), Write(a2), run_time=rt)
        self.wait(D[5] - rt)

        fin = Text("= pi r squared in the limit", font_size=24, color=GREEN).move_to(DOWN * 0.1)
        rt = 0.85
        self.play(FadeOut(a1), FadeOut(a2), Write(fin), run_time=rt)
        self.wait(D[6] - rt)

        prev = VGroup(title, fin)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text("Flattening annuli builds a triangle with base 2 pi r and height r.", font_size=22)
        rt = 1.0
        self.play(FadeOut(prev), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
