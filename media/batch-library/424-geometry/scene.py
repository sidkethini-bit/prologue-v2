from manim import *
import numpy as np


class GenScene424(Scene):
    def construct(self):
        D = [5.8, 6.69, 5.42, 5.95, 5.95, 6.76, 6.12, 6.98] * 8
        title = Text("Circumcenter and Circumcircle", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)

        A = UP * 1.35 + LEFT * 0.1
        B = DOWN * 1.0 + LEFT * 1.9
        C = DOWN * 0.85 + RIGHT * 1.85
        tri = Polygon(A, B, C, color=BLUE)
        la, lb, lc = Text("A", font_size=22).next_to(A, UP, buff=0.08), Text("B", font_size=22).next_to(B, DL, buff=0.08), Text("C", font_size=22).next_to(C, DR, buff=0.08)
        body = VGroup(tri, la, lb, lc)
        rt = 1.0
        self.play(Create(tri), Write(la), Write(lb), Write(lc), run_time=rt)
        self.wait(D[1] - rt)

        def perp_bis(p, q, color=YELLOW):
            mid = (p + q) / 2
            d = q - p
            n = np.array([-d[1], d[0], 0.0])
            n = n / np.linalg.norm(n[:2]) * 1.8
            return DashedLine(mid - n, mid + n, color=color)

        b1 = perp_bis(B, C, GREEN)
        b2 = perp_bis(A, C, TEAL)
        b3 = perp_bis(A, B, ORANGE)
        cap = Text("Perpendicular bisectors of each side", font_size=22).move_to(DOWN * 2.35)
        rt = 1.05
        self.play(Create(b1), Create(b2), Create(b3), Write(cap), run_time=rt)
        self.wait(D[2] - rt)

        def meet_bisectors(p1, p2, p3, p4):
            """Intersection of lines p1+tn and p3+sm in xy."""
            d1, d2 = (p2 - p1)[:2], (p4 - p3)[:2]
            A = np.array([[d1[0], -d2[0]], [d1[1], -d2[1]]])
            b = (p3 - p1)[:2]
            t = np.linalg.solve(A, b)
            out = p1 + t[0] * np.array([d1[0], d1[1], 0.0])
            return out

        m1, m2 = (B + C) / 2, (A + C) / 2
        n1 = np.array([-(C - B)[1], (C - B)[0], 0.0])
        n2 = np.array([-(C - A)[1], (C - A)[0], 0.0])
        O = meet_bisectors(m1, m1 + n1, m2, m2 + n2)
        dotO = Dot(O, color=RED, radius=0.07)
        lO = Text("O", font_size=22).next_to(O, UR, buff=0.08)
        cap2 = Text("They concur at the circumcenter O", font_size=22).move_to(DOWN * 2.35)
        rt = 1.0
        self.play(FadeOut(cap), FadeIn(dotO), Write(lO), Write(cap2), run_time=rt)
        self.wait(D[3] - rt)

        R = float(np.linalg.norm(A[:2] - O[:2]))
        circ = Circle(radius=R, color=PURPLE).move_to(O)
        cap3 = Text("Circle through A, B, C centered at O", font_size=22).move_to(DOWN * 2.35)
        rt = 1.05
        self.play(FadeOut(cap2), Create(circ), Write(cap3), run_time=rt)
        self.wait(D[4] - rt)

        d1 = DashedLine(O, A, color=GRAY)
        d2 = DashedLine(O, B, color=GRAY)
        d3 = DashedLine(O, C, color=GRAY)
        eqt = Text("OA = OB = OC = radius R", font_size=22).move_to(UP * 2.05)
        rt = 1.0
        self.play(Create(d1), Create(d2), Create(d3), Write(eqt), run_time=rt)
        self.wait(D[5] - rt)

        note = Text("O is equidistant from vertices; bisectors locate that center", font_size=22).move_to(UP * 2.0)
        rt = 0.9
        self.play(FadeOut(cap3), FadeOut(eqt), Write(note), run_time=rt)
        self.wait(D[6] - rt)

        prev = VGroup(title, body, b1, b2, b3, dotO, lO, circ, d1, d2, d3, note)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text("Circumcenter: meet of side bisectors; circumradius matches OA, OB, OC.", font_size=22)
        rt = 1.0
        self.play(FadeOut(prev), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
