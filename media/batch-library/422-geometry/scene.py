from manim import *
import numpy as np


class GenScene422(Scene):
    def construct(self):
        D = [5.73, 5.92, 6.48, 5.59, 6.33, 7.48, 6.19, 8.11] * 8
        i = 0
        title = Text("Medians and the Centroid", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.75
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        A, B, C = np.array([-2.0, -0.9, 0.0]), np.array([2.0, -0.9, 0.0]), np.array([0.2, 1.35, 0.0])
        tri = Polygon(A, B, C, color=BLUE, stroke_width=3)
        la, lb, lc = MathTex("A", font_size=24).next_to(A, LEFT, 0.12), MathTex("B", font_size=24).next_to(B, RIGHT, 0.12), MathTex("C", font_size=24).next_to(C, UP, 0.12)
        cap = Text("Triangle ABC", font_size=22).shift(DOWN * 1.95)
        main = VGroup(tri, la, lb, lc, cap)
        rt = 1.25
        self.play(Create(tri), Write(la), Write(lb), Write(lc), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        Dm = (B + C) / 2
        Em = (A + C) / 2
        Fm = (A + B) / 2
        dD = Dot(Dm, color=YELLOW)
        dE = Dot(Em, color=YELLOW)
        dF = Dot(Fm, color=YELLOW)
        tD = MathTex("D", font_size=22).next_to(Dm, DOWN, 0.1)
        tE = MathTex("E", font_size=22).next_to(Em, LEFT, 0.1)
        tF = MathTex("F", font_size=22).next_to(Fm, DOWN, 0.1)
        cap2 = Text("Midpoints of each side", font_size=22).shift(DOWN * 1.95)
        main2 = VGroup(tri, la, lb, lc, dD, dE, dF, tD, tE, tF, cap2)
        rt = 0.35
        self.play(FadeOut(cap), run_time=rt)
        r0 = rt
        rt = 1.2
        self.play(FadeIn(dD), FadeIn(dE), FadeIn(dF), Write(tD), Write(tE), Write(tF), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        mA = Line(A, Dm, color=GREEN)
        mB = Line(B, Em, color=GREEN)
        mC = Line(C, Fm, color=GREEN)
        cap3 = Text("Medians join vertices to opposite midpoints", font_size=22).shift(DOWN * 1.95)
        main3 = VGroup(tri, la, lb, lc, dD, dE, dF, tD, tE, tF, mA, mB, mC, cap3)
        rt = 0.35
        self.play(FadeOut(cap2), run_time=rt)
        r0 = rt
        rt = 1.15
        self.play(Create(mA), Create(mB), Create(mC), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        Gp = (A + B + C) / 3.0
        dG = Dot(Gp, color=RED)
        tG = MathTex("G", font_size=24, color=RED).next_to(Gp, UR, 0.12)
        cap4 = Text("All three medians meet at centroid G", font_size=22).shift(DOWN * 1.95)
        main4 = VGroup(tri, la, lb, lc, dD, dE, dF, tD, tE, tF, mA, mB, mC, dG, tG, cap4)
        rt = 0.35
        self.play(FadeOut(cap3), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(FadeIn(dG), Write(tG), FadeIn(cap4), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        segA = Line(A, Gp, color=ORANGE, stroke_width=4)
        segB = Line(Gp, Dm, color=ORANGE, stroke_width=4)
        rtxt = MathTex(r"\frac{AG}{GM}=2", font_size=26, color=ORANGE).shift(UP * 0.05)
        cap5 = Text("On a median, vertex-to-G is twice G-to-midpoint", font_size=22).shift(DOWN * 1.95)
        main5 = VGroup(tri, la, lb, lc, dD, dE, dF, tD, tE, tF, mA, mB, mC, dG, tG, segA, segB, rtxt, cap5)
        rt = 0.35
        self.play(FadeOut(cap4), run_time=rt)
        r0 = rt
        rt = 1.2
        self.play(Create(segA), Create(segB), Write(rtxt), FadeIn(cap5), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        note = Text("Same two-to-one ratio holds along the other medians", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(VGroup(main5)), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(note), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, note)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "Medians of a triangle concur at the centroid G.\nEach median is split 2:1 from vertex to midpoint.",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.1
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
