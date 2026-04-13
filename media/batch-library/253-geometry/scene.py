from manim import *
import numpy as np


class GenScene253(Scene):
    def construct(self):
        D = [5.83, 6.12, 5.61, 6.12, 5.83, 6.5, 6.31, 5.9] * 8
        title = Text("Secant and Tangent Angles", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)

        O = ORIGIN
        circ = Circle(radius=1.35, color=BLUE).move_to(O)
        P = RIGHT * 2.5 + UP * 0.2
        T = circ.point_at_angle(40 * DEGREES)
        S1 = circ.point_at_angle(200 * DEGREES)
        tan = Line(T, P, color=YELLOW)
        sec = Line(P, S1, color=GREEN)
        arc1 = Arc(radius=1.35, start_angle=40 * DEGREES, angle=70 * DEGREES, arc_center=O, color=RED)
        arc2 = Arc(radius=1.35, start_angle=200 * DEGREES, angle=120 * DEGREES, arc_center=O, color=ORANGE)
        tP = Text("P", font_size=22).next_to(P, RIGHT, buff=0.1)
        cap = Text("Tangent + secant from external P", font_size=22).move_to(DOWN * 2.35)
        body = VGroup(circ, tan, sec, arc1, arc2, tP, cap)
        rt = 1.1
        self.play(Create(circ), Create(tan), Create(sec), Create(arc1), Create(arc2), Write(tP), Write(cap), run_time=rt)
        self.wait(D[1] - rt)

        f1 = Text("Angle = one half times absolute arc difference", font_size=22).move_to(UP * 0.1)
        f2 = Text("theta = 1/2 |far arc - near arc|", font_size=22).next_to(f1, DOWN, buff=0.35)
        rt = 0.95
        self.play(FadeOut(body), Write(f1), Write(f2), run_time=rt)
        self.wait(D[2] - rt)

        P2 = RIGHT * 2.2 + UP * 0.15
        s1 = Line(P2, circ.point_at_angle(210 * DEGREES), color=GREEN)
        s2 = Line(P2, circ.point_at_angle(30 * DEGREES), color=TEAL)
        circ2 = Circle(radius=1.35, color=BLUE).move_to(O)
        tP2 = Text("P", font_size=22).next_to(P2, RIGHT, buff=0.08)
        c2 = Text("Two secants from P", font_size=22).move_to(DOWN * 2.35)
        body2 = VGroup(circ2, s1, s2, tP2, c2)
        rt = 1.05
        self.play(FadeOut(f1), FadeOut(f2), Create(circ2), Create(s1), Create(s2), Write(tP2), Write(c2), run_time=rt)
        self.wait(D[3] - rt)

        g1 = Text("Same formula: angle = 1/2 |arc1 - arc2|", font_size=22).move_to(UP * 0.2)
        g2 = Text("Use intercepted arcs between the four points", font_size=22).next_to(g1, DOWN, buff=0.3)
        rt = 0.9
        self.play(FadeOut(body2), Write(g1), Write(g2), run_time=rt)
        self.wait(D[4] - rt)

        ex = VGroup(
            Text("Example: arcs 100 deg and 40 deg", font_size=22),
            Text("Angle = 1/2 |100 - 40| = 30 degrees", font_size=22),
        ).arrange(DOWN, buff=0.4).move_to(ORIGIN)
        rt = 1.0
        self.play(FadeOut(g1), FadeOut(g2), Write(ex), run_time=rt)
        self.wait(D[5] - rt)

        rec = Text("Tangent case uses one arc and a zero-width degenerate arc", font_size=22).move_to(UP * 0.15)
        rt = 0.85
        self.play(FadeOut(ex), Write(rec), run_time=rt)
        self.wait(D[6] - rt)

        prev = VGroup(title, rec)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text("External angle equals half the difference of intercepted arcs.", font_size=22)
        rt = 1.0
        self.play(FadeOut(prev), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
