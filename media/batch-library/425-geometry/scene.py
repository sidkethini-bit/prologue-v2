from manim import *
import numpy as np


class GenScene425(Scene):
    def construct(self):
        D = [7.32, 8.76, 9.4, 6.38, 8.16, 9.38, 7.56, 8.4] * 8
        i = 0
        title = Text("Incenter and Inscribed Circle", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        A = np.array([0.0, 1.6, 0.0])
        B = np.array([-2.0, -1.2, 0.0])
        C = np.array([2.0, -1.2, 0.0])
        a = np.linalg.norm(B - C)
        b = np.linalg.norm(C - A)
        c_len = np.linalg.norm(A - B)
        I_pt = (a * A + b * B + c_len * C) / (a + b + c_len)
        s = 0.5 * (a + b + c_len)
        area = abs(A[0] * (B[1] - C[1]) + B[0] * (C[1] - A[1]) + C[0] * (A[1] - B[1])) / 2
        rin = area / s

        tri = Polygon(A, B, C, color=WHITE, stroke_width=3)
        la = MathTex("A", font_size=26).next_to(A, UP, buff=0.1)
        lb = MathTex("B", font_size=26).next_to(B, DL, buff=0.1)
        lc = MathTex("C", font_size=26).next_to(C, DR, buff=0.1)
        lbl = VGroup(la, lb, lc)
        cap = Text("Triangle ABC", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 1.0
        self.play(Create(tri), Write(lbl), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        def bis_line(P, Q, R):
            u = (Q - P) / np.linalg.norm(Q - P)
            v = (R - P) / np.linalg.norm(R - P)
            w = u + v
            w = w / np.linalg.norm(w)
            return DashedLine(P, P + w * 3.0, color=YELLOW, stroke_width=2)

        b1 = bis_line(A, B, C)
        b2 = bis_line(B, C, A)
        b3 = bis_line(C, A, B)
        cap2 = Text("Draw the angle bisectors from each vertex", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 1.0
        self.play(FadeOut(cap), Create(b1), Create(b2), Create(b3), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        dot_I = Dot(I_pt, color=RED, radius=0.08)
        lI = MathTex("I", font_size=28, color=RED).next_to(dot_I, UR, buff=0.08)
        cap3 = Text("All three bisectors meet at the incenter I", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.9
        self.play(FadeOut(cap2), FadeIn(dot_I), Write(lI), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        circ = Circle(radius=rin, color=ORANGE, stroke_width=2).move_to(I_pt)
        cap4 = Text("The inscribed circle is tangent to all three sides", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 1.0
        self.play(FadeOut(cap3), Create(circ), FadeIn(cap4), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        def perp_foot(Q, R):
            v = R - Q
            t = np.dot(I_pt - Q, v) / np.dot(v, v)
            return Q + t * v

        p1 = DashedLine(I_pt, perp_foot(B, C), color=PURPLE, stroke_width=2)
        p2 = DashedLine(I_pt, perp_foot(C, A), color=PURPLE, stroke_width=2)
        p3 = DashedLine(I_pt, perp_foot(A, B), color=PURPLE, stroke_width=2)
        rl = MathTex("r", font_size=24, color=PURPLE).next_to(p1, RIGHT, buff=0.05)
        cap5 = Text("Distance from I to each side equals the inradius r", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 1.0
        self.play(FadeOut(cap4), Create(p1), Create(p2), Create(p3), Write(rl), FadeIn(cap5), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        form = MathTex(r"r = \frac{\text{Area}}{s}", font_size=28).next_to(tri, RIGHT, buff=0.6)
        cap6 = Text("Inradius equals triangle area divided by semi-perimeter", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.9
        self.play(FadeOut(cap5), Write(form), FadeIn(cap6), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        self.play(FadeOut(VGroup(title, tri, lbl, b1, b2, b3, dot_I, lI, circ, p1, p2, p3, rl, form, cap6)), run_time=0.4)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text("The incenter is where angle bisectors meet.\nThe inscribed circle touches all three sides at the inradius.", font_size=22).next_to(kt, DOWN, buff=0.3)
        rt = 1.0
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - 0.4 - rt)
        self.wait(5)
