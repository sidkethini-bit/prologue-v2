from manim import *
import numpy as np


class GenScene31(Scene):
    def construct(self):
        D = [7.2, 7.8, 6.79, 8.2, 7.51, 7.29, 7.48, 8.61] * 8
        i = 0
        title = Text("3D Shapes from 2D Nets", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.75
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        s = 0.95
        off = LEFT * 0.2 + UP * 0.05
        cells = [ORIGIN, RIGHT * s, RIGHT * 2 * s, RIGHT * s + UP * s, RIGHT * s + DOWN * s]
        squares = VGroup(*[Square(side_length=s, color=BLUE, stroke_width=2.5).move_to(c + off) for c in cells])
        cap = Text("Cross-shaped net of six squares (cube unfolding)", font_size=22).shift(DOWN * 2.05)
        main = VGroup(squares, cap)
        rt = 1.35
        self.play(LaggedStart(*[Create(sq) for sq in squares], lag_ratio=0.12), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        lab = Text("Cube net → 6 faces, 12 edges, 8 vertices", font_size=22, color=YELLOW).shift(UP * 1.55)
        main2 = VGroup(squares, cap, lab)
        rt = 0.35
        self.play(FadeOut(cap), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(FadeIn(lab), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        base = RegularPolygon(3, radius=1.15, color=TEAL, stroke_width=2.8).shift(LEFT * 0.1 + DOWN * 0.15)
        h = 1.15 * np.sqrt(3) / 2.0
        v0, v1, v2 = base.get_vertices()
        extras = VGroup(
            RegularPolygon(3, radius=1.15, color=TEAL, stroke_width=2.8).rotate(PI).move_to(v1 + DOWN * h * 1.05 + LEFT * 0.1),
            RegularPolygon(3, radius=1.15, color=TEAL, stroke_width=2.8).rotate(PI / 3).move_to(v0 + LEFT * h * 0.9 + UP * h * 0.35),
            RegularPolygon(3, radius=1.15, color=TEAL, stroke_width=2.8).rotate(-PI / 3).move_to(v2 + RIGHT * h * 0.9 + UP * h * 0.35),
        )
        cap2 = Text("Tetrahedron net: center triangle plus three outward flaps", font_size=22).shift(DOWN * 2.05)
        rt = 0.35
        self.play(FadeOut(VGroup(squares, lab)), run_time=rt)
        r0 = rt
        rt = 1.45
        self.play(Create(base), LaggedStart(*[Create(e) for e in extras], lag_ratio=0.15), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        lab2 = Text("Tetrahedron net → 4 faces, 6 edges, 4 vertices", font_size=22, color=YELLOW).shift(UP * 1.55)
        main3 = VGroup(base, extras, cap2, lab2)
        rt = 0.35
        self.play(FadeOut(cap2), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(FadeIn(lab2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        note = Text("Nets are flat patterns that fold along edges into closed solids", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(VGroup(base, extras, lab2)), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(note), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        cmp = Text("Cube: six square faces; tetrahedron: four triangular faces", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(note), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(cmp), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, cmp)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "A net is a 2D layout of faces that folds into a polyhedron.\nCube nets use six squares; tetrahedron nets use four triangles.",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.1
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
