from manim import *
import numpy as np


class GenScene32(Scene):
    def construct(self):
        D = [8.04, 6.02, 6.74, 6.14, 7.68, 5.68, 6.21, 6.57] * 8
        i = 0
        title = Text("Rigid Motions on a Grid", font_size=28, color=GOLD).to_edge(UP)
        rt = 1.0
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        def grid():
            g = VGroup()
            for k in range(-3, 4):
                g.add(Line(LEFT * 2.4 + UP * k * 0.55, RIGHT * 2.4 + UP * k * 0.55, color=GRAY, stroke_width=1))
                g.add(Line(LEFT * k * 0.55 + DOWN * 2.0, LEFT * k * 0.55 + UP * 2.0, color=GRAY, stroke_width=1))
            return g

        def Lshape(color=BLUE):
            s = 0.55
            cells = [ORIGIN, RIGHT * s, UP * s]
            polys = [Square(side_length=s, fill_color=color, fill_opacity=0.75, stroke_width=2, stroke_color=WHITE).shift(c) for c in cells]
            return VGroup(*polys)

        g = grid()
        L = Lshape()
        cap = Text("L-shaped figure on a square grid", font_size=22).shift(DOWN * 2.05)
        main = VGroup(g, L, cap)
        rt = 1.55
        self.play(Create(g), FadeIn(L), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        g, L = grid(), Lshape()
        Lt = L.copy().shift(RIGHT * 1.1 + UP * 0.55)
        ar = Arrow(L.get_center(), Lt.get_center(), buff=0.25, color=YELLOW, stroke_width=3)
        cap = Text("Translation: slide right and up", font_size=22).shift(DOWN * 2.05)
        main = VGroup(g, L, Lt, ar, cap)
        rt = 1.55
        self.play(Create(g), FadeIn(L), FadeIn(Lt), GrowArrow(ar), FadeIn(cap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        g = grid()
        L = Lshape(TEAL)
        mirror = DashedLine(UP * 1.65 + LEFT * 0.4, DOWN * 1.65 + LEFT * 0.4, color=RED, stroke_width=3)
        ml = Text("mirror line", font_size=22, color=RED).next_to(mirror, LEFT, buff=0.12)
        Lr = L.copy().flip(axis=mirror.get_unit_vector(), about_point=mirror.get_center())
        cap = Text("Reflection: flip across a line", font_size=22).shift(DOWN * 2.05)
        main = VGroup(g, mirror, ml, L, Lr, cap)
        rt = 1.65
        self.play(Create(g), Create(mirror), Write(ml), FadeIn(L), FadeIn(Lr), FadeIn(cap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        g = grid()
        L = Lshape(GREEN)
        ctr = Dot(LEFT * 0.55 + DOWN * 0.2, color=WHITE, radius=0.08)
        cl = Text("center of rotation", font_size=22).next_to(ctr, DR, buff=0.08)
        ang = Arc(radius=0.45, start_angle=20 * DEGREES, angle=90 * DEGREES, arc_center=ctr.get_center(), color=YELLOW)
        Lr = L.copy().rotate(90 * DEGREES, about_point=ctr.get_center())
        cap = Text("Rotation: 90° about a point", font_size=22).shift(DOWN * 2.05)
        main = VGroup(g, L, Lr, ctr, cl, ang, cap)
        rt = 1.7
        self.play(Create(g), FadeIn(L), FadeIn(Lr), FadeIn(ctr), Write(cl), Create(ang), FadeIn(cap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        t = Text("Translation preserves orientation; reflection reverses it;\nrotation turns the figure around a fixed pivot.", font_size=22).shift(UP * 0.05)
        main = VGroup(t)
        rt = 1.15
        self.play(FadeIn(t), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        t2 = Text("Each map sends every grid point to another grid point here", font_size=22).shift(UP * 0.05)
        main = VGroup(t2)
        rt = 1.05
        self.play(FadeIn(t2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.5
        self.play(FadeOut(VGroup(title, main)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text("Translation slides, reflection flips across a line,\nrotation spins about a point — compose them for complex motions.", font_size=22).next_to(kt, DOWN, buff=0.3)
        rt = 1.05
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
