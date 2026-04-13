from manim import *
import numpy as np


class GenScene415(Scene):
    def construct(self):
        D = [5.8, 6.98, 7.32, 6.45, 6.84, 5.68, 6.74, 6.93] * 8
        title = Text("Types of Triangles", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)

        def tri_pts(scale=1.0):
            return [UP * scale, scale * (DOWN + LEFT), scale * (DOWN + RIGHT)]

        t1 = Polygon(*tri_pts(0.55), color=BLUE).shift(LEFT * 2.2)
        ticks = VGroup(*[Line(ORIGIN, RIGHT * 0.12, color=WHITE).move_to(t1.get_center() + v * 0.35) for v in [UP * 0.9 + LEFT * 0.5, UP * 0.9 + RIGHT * 0.5, DOWN * 0.95]])
        lb1 = Text("Equilateral: three equal sides", font_size=22).move_to(DOWN * 2.25)
        body = VGroup(t1, ticks, lb1)
        rt = 1.05
        self.play(Create(t1), Create(ticks), Write(lb1), run_time=rt)
        self.wait(D[1] - rt)

        t2 = Polygon(UP * 0.6, DOWN * 0.5 + LEFT * 0.9, DOWN * 0.5 + RIGHT * 0.5, color=TEAL).shift(LEFT * 0.1)
        tk = VGroup(Line(t2.get_vertices()[1] + 0.08 * UR, t2.get_vertices()[1] + 0.08 * UR + 0.14 * RIGHT))
        tk.add(Line(t2.get_vertices()[2] + 0.08 * UL, t2.get_vertices()[2] + 0.08 * UL + 0.14 * LEFT))
        t3 = Polygon(UP * 0.45, DOWN * 0.65 + LEFT * 0.35, DOWN * 0.35 + RIGHT * 0.95, color=PURPLE).shift(RIGHT * 2.0)
        lb2 = Text("Isosceles: two equal; Scalene: all different", font_size=22).move_to(DOWN * 2.25)
        rt = 1.05
        self.play(FadeOut(body), Create(t2), Create(tk), Create(t3), Write(lb2), run_time=rt)
        self.wait(D[2] - rt)

        a1 = Polygon(UP * 0.55, DOWN * 0.55 + LEFT * 0.65, DOWN * 0.55 + RIGHT * 0.65, color=GREEN)
        lb3 = Text("Acute: every angle under ninety degrees", font_size=22).move_to(DOWN * 2.25)
        rt = 0.95
        self.play(FadeOut(t2), FadeOut(tk), FadeOut(t3), FadeOut(lb2), Create(a1), Write(lb3), run_time=rt)
        self.wait(D[3] - rt)

        r1 = Polygon(ORIGIN, UP * 0.85, RIGHT * 0.85, color=RED).shift(DOWN * 0.35 + LEFT * 0.1)
        sq = Square(side_length=0.16, color=WHITE).move_to(r1.get_vertices()[0] + UR * 0.08)
        lb4 = Text("Right: one ninety-degree corner with square marker", font_size=22).move_to(DOWN * 2.25)
        rt = 1.0
        self.play(FadeOut(a1), FadeOut(lb3), Create(r1), Create(sq), Write(lb4), run_time=rt)
        self.wait(D[4] - rt)

        o1 = Polygon(UP * 0.75 + LEFT * 0.05, DOWN * 0.45 + LEFT * 0.95, DOWN * 0.25 + RIGHT * 0.85, color=ORANGE)
        lb5 = Text("Obtuse: one angle greater than ninety degrees", font_size=22).move_to(DOWN * 2.25)
        rt = 1.0
        self.play(FadeOut(r1), FadeOut(sq), FadeOut(lb4), Create(o1), Write(lb5), run_time=rt)
        self.wait(D[5] - rt)

        sumr = Text("Side labels classify lengths; angle sum stays one eighty in every triangle", font_size=22).move_to(UP * 0.15)
        rt = 0.9
        self.play(FadeOut(o1), FadeOut(lb5), Write(sumr), run_time=rt)
        self.wait(D[6] - rt)

        prev = VGroup(title, sumr)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text("Equilateral, isosceles, scalene by sides; acute, right, obtuse by largest angle.", font_size=22)
        rt = 1.0
        self.play(FadeOut(prev), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
