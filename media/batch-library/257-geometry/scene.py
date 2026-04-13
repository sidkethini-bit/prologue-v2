from manim import *
import numpy as np


class GenScene257(Scene):
    def construct(self):
        D = [6.14, 6.57, 6.4, 6.14, 5.8, 6.4, 6.26, 7.08] * 8
        title = Text("Power of a Point", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)

        O = ORIGIN
        c = Circle(radius=1.2, color=BLUE).move_to(O)
        P = O
        A = c.point_at_angle(PI)
        B = c.point_at_angle(0)
        C = c.point_at_angle(PI / 2)
        Dm = c.point_at_angle(-PI / 2)
        L1 = Line(A, B, color=YELLOW)
        L3 = Line(C, Dm, color=GREEN)
        dotp = Dot(P, radius=0.06, color=WHITE)
        tP = Text("P", font_size=22).next_to(P, DR, buff=0.08)
        eq = Text("PA times PB = PC times PD (P inside)", font_size=22).move_to(DOWN * 2.35)
        body = VGroup(c, L1, L3, dotp, tP, eq)
        rt = 1.05
        self.play(Create(c), Create(L1), Create(L3), FadeIn(dotp), Write(tP), Write(eq), run_time=rt)
        self.wait(D[1] - rt)

        n1 = Text("Example: PA=2, PB=4.5 gives product 9", font_size=22).move_to(UP * 0.1)
        n2 = Text("Then PC times PD must also equal 9", font_size=22).next_to(n1, DOWN, buff=0.35)
        rt = 0.95
        self.play(FadeOut(body), Write(n1), Write(n2), run_time=rt)
        self.wait(D[2] - rt)

        P2 = O + RIGHT * 2.0 + UP * 0.1
        c2 = Circle(radius=1.15, color=BLUE).move_to(O)
        Qa = c2.point_at_angle(160 * DEGREES)
        Qb = c2.point_at_angle(220 * DEGREES)
        Ra = c2.point_at_angle(30 * DEGREES)
        Rb = c2.point_at_angle(-20 * DEGREES)
        s1 = Line(P2, Qa, color=YELLOW)
        s2 = Line(P2, Qb, color=YELLOW)
        s3 = Line(P2, Ra, color=GREEN)
        s4 = Line(P2, Rb, color=GREEN)
        e2 = Text("PA times PB = PC times PD (P outside)", font_size=22).move_to(DOWN * 2.35)
        body2 = VGroup(c2, s1, s2, s3, s4, e2)
        rt = 1.05
        self.play(FadeOut(n1), FadeOut(n2), Create(c2), Create(s1), Create(s2), Create(s3), Create(s4), Write(e2), run_time=rt)
        self.wait(D[3] - rt)

        n3 = Text("Example: 3 times 12 = 4 times 9 = 36", font_size=22).move_to(ORIGIN)
        rt = 0.9
        self.play(FadeOut(body2), Write(n3), run_time=rt)
        self.wait(D[4] - rt)

        P3 = RIGHT * 2.15 + UP * 0.05
        c3 = Circle(radius=1.15, color=BLUE).move_to(O)
        Tt = c3.point_at_angle(85 * DEGREES)
        Ua = c3.point_at_angle(200 * DEGREES)
        Ub = c3.point_at_angle(255 * DEGREES)
        tln = Line(P3, Tt, color=YELLOW)
        uln = Line(P3, Ua, color=GREEN)
        uln2 = Line(P3, Ub, color=GREEN)
        e3 = Text("PT squared = PA times PB (tangent-secant)", font_size=22).move_to(DOWN * 2.35)
        body3 = VGroup(c3, tln, uln, uln2, e3)
        rt = 1.05
        self.play(FadeOut(n3), Create(c3), Create(tln), Create(uln), Create(uln2), Write(e3), run_time=rt)
        self.wait(D[5] - rt)

        n4 = Text("Example: PT=6 and PA times PB = 36", font_size=22).move_to(UP * 0.15)
        n5 = Text("Because 6 squared equals thirty-six", font_size=22).next_to(n4, DOWN, buff=0.35)
        rt = 0.95
        self.play(FadeOut(body3), Write(n4), Write(n5), run_time=rt)
        self.wait(D[6] - rt)

        prev = VGroup(title, n4, n5)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text("Chord, secant, and tangent products encode the same power at P.", font_size=22)
        rt = 1.0
        self.play(FadeOut(prev), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
