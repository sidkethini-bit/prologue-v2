from manim import *
import numpy as np


class GenScene97(Scene):
    def construct(self):
        D = [6.84, 6.98, 5.3, 5.95, 4.82, 5.78, 6.57, 6.19] * 8
        title = Text("Euler's Polyhedron Formula", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)

        s = 0.9
        tetr = Polygon(UP * s, s * (DOWN + LEFT * 0.9), s * (DOWN + RIGHT * 0.9), color=BLUE)
        tetr2 = Polygon(UP * s + RIGHT * 1.5, s * (DOWN + LEFT * 0.9) + RIGHT * 1.5, s * (DOWN + RIGHT * 0.9) + RIGHT * 1.5, color=BLUE).shift(UP * 0.35)
        edge = Line(tetr.get_vertices()[1], tetr2.get_vertices()[1], color=YELLOW)
        net = VGroup(tetr, tetr2, edge).scale(0.65).shift(LEFT * 0.3)
        cap = Text("Tetrahedron net (V=4, E=6, F=4)", font_size=22).move_to(DOWN * 2.35)
        body = VGroup(net, cap)
        rt = 1.05
        self.play(Create(net), Write(cap), run_time=rt)
        self.wait(D[1] - rt)

        chk1 = Text("4 - 6 + 4 = 2", font_size=26, color=GREEN).move_to(ORIGIN + UP * 0.1)
        rt = 0.9
        self.play(FadeOut(body), Write(chk1), run_time=rt)
        self.wait(D[2] - rt)

        sq = Square(side_length=1.6, color=TEAL).shift(LEFT * 0.85 + DOWN * 0.15)
        sq2 = Square(side_length=1.6, color=TEAL).shift(RIGHT * 0.85 + DOWN * 0.15)
        join = Line(sq.get_right(), sq2.get_left(), color=YELLOW)
        cube2d = VGroup(sq, sq2, join)
        cap2 = Text("Cube flattened faces hint (V=8, E=12, F=6)", font_size=22).move_to(DOWN * 2.35)
        rt = 1.0
        self.play(FadeOut(chk1), Create(cube2d), Write(cap2), run_time=rt)
        self.wait(D[3] - rt)

        chk2 = Text("8 - 12 + 6 = 2", font_size=26, color=GREEN).move_to(ORIGIN + UP * 0.1)
        rt = 0.9
        self.play(FadeOut(cube2d), FadeOut(cap2), Write(chk2), run_time=rt)
        self.wait(D[4] - rt)

        tbl = VGroup(
            Text("Solid      V   E   F   V-E+F", font_size=22),
            Text("Tetra      4   6   4     2", font_size=22),
            Text("Cube       8  12   6     2", font_size=22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(ORIGIN)
        rt = 1.0
        self.play(FadeOut(chk2), Write(tbl), run_time=rt)
        self.wait(D[5] - rt)

        euler = Text("V - E + F = 2 for convex polyhedra (sphere-like)", font_size=22).move_to(UP * 0.15)
        rt = 0.9
        self.play(FadeOut(tbl), Write(euler), run_time=rt)
        self.wait(D[6] - rt)

        prev = VGroup(title, euler)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text("Vertices minus edges plus faces stays two for these closed 3D shapes.", font_size=22)
        rt = 1.0
        self.play(FadeOut(prev), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
