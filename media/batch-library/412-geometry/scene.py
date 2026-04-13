from manim import *
import numpy as np


class GenScene412(Scene):
    def construct(self):
        D = [6.86, 5.49, 6.07, 5.66, 4.87, 5.76, 6.0, 6.0] * 8
        title = Text("Basic building blocks of geometry", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)

        dot = Dot(ORIGIN + LEFT * 3, radius=0.12, color=YELLOW)
        t0 = Text("Point: location, no size", font_size=24).next_to(title, DOWN, buff=0.35)
        rt = 0.95
        self.play(Write(t0), GrowFromCenter(dot), run_time=rt)
        self.wait(D[1] - rt)

        ln = Line(LEFT * 2 + DOWN * 0.8, RIGHT * 2.2 + DOWN * 0.8, color=BLUE)
        arr = DoubleArrow(ln.get_start(), ln.get_end(), buff=0, color=BLUE, stroke_width=3)
        t1 = Text("Line: infinite both ways", font_size=24).next_to(title, DOWN, buff=0.35)
        rt = 1.05
        self.play(FadeOut(t0), FadeOut(dot), Write(t1), Create(arr), run_time=rt)
        self.wait(D[2] - rt)

        ray = Arrow(LEFT * 2 + DOWN * 0.5, RIGHT * 2.5 + DOWN * 0.5, buff=0, color=GREEN, stroke_width=4)
        t2 = Text("Ray: one endpoint, infinite one way", font_size=24).next_to(title, DOWN, buff=0.35)
        rt = 1.0
        self.play(FadeOut(t1), FadeOut(arr), Write(t2), Create(ray), run_time=rt)
        self.wait(D[3] - rt)

        seg = Line(LEFT * 1.5 + UP * 0.2, RIGHT * 1.5 + UP * 0.2, color=ORANGE, stroke_width=5)
        d0, d1 = Dot(seg.get_start(), color=WHITE), Dot(seg.get_end(), color=WHITE)
        t3 = Text("Segment: two endpoints, finite", font_size=24).next_to(title, DOWN, buff=0.35)
        rt = 1.05
        self.play(FadeOut(t2), FadeOut(ray), Write(t3), Create(seg), Create(d0), Create(d1), run_time=rt)
        self.wait(D[4] - rt)

        plane = Polygon([-2.6, -0.9, 0], [2.4, -1.1, 0], [2.8, 0.9, 0], [-2.2, 1.1, 0], color=TEAL, fill_opacity=0.2, stroke_width=2)
        t4 = Text("Plane: flat surface, unbounded", font_size=24).next_to(title, DOWN, buff=0.35)
        rt = 1.1
        self.play(FadeOut(t3), FadeOut(seg), FadeOut(d0), FadeOut(d1), Write(t4), Create(plane), run_time=rt)
        self.wait(D[5] - rt)

        recap = Text("Primitives model space: dimension 0 through 2", font_size=22).next_to(title, DOWN, buff=0.35)
        rt = 0.95
        self.play(FadeOut(t4), FadeOut(plane), Write(recap), run_time=rt)
        self.wait(D[6] - rt)

        self.play(FadeOut(recap), FadeOut(title))
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text("Point, line, ray, segment, plane — precise language for constructions", font_size=22)
        rt = 1.0
        self.play(Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
