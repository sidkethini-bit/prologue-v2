from manim import *
import numpy as np


class GenScene423(Scene):
    def construct(self):
        D = [7.03, 7.08, 9.67, 9.02, 8.11, 8.66, 6.36, 7.82] * 8
        i = 0
        title = Text("Altitudes and the Orthocenter", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        A, B, C = np.array([-2.5, 1.8, 0]), np.array([-1.8, -1.2, 0]), np.array([2.2, -1.2, 0])
        tri = Polygon(A, B, C, color=WHITE, stroke_width=3)
        la = MathTex("A", font_size=26).next_to(A, UP, buff=0.1)
        lb = MathTex("B", font_size=26).next_to(B, DL, buff=0.1)
        lc = MathTex("C", font_size=26).next_to(C, DR, buff=0.1)
        lbl = VGroup(la, lb, lc)
        cap = Text("Acute triangle ABC: all angles less than 90 degrees", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 1.0
        self.play(Create(tri), Write(lbl), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        def foot(P, Q, R):
            v = R - Q
            t = np.dot(P - Q, v) / np.dot(v, v)
            return Q + t * v

        fA = foot(A, B, C)
        altA = Line(A, fA, color=YELLOW, stroke_width=3)
        capA = Text("Altitude from A perpendicular to BC", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.8
        self.play(FadeOut(cap), Create(altA), FadeIn(capA), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        fB = foot(B, C, A)
        altB = Line(B, fB, color=TEAL, stroke_width=3)
        capB = Text("Altitude from B perpendicular to CA", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.8
        self.play(FadeOut(capA), Create(altB), FadeIn(capB), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        fC = foot(C, A, B)
        altC = Line(C, fC, color=ORANGE, stroke_width=3)
        capC = Text("Altitude from C perpendicular to AB", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.8
        self.play(FadeOut(capB), Create(altC), FadeIn(capC), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        def perp(v):
            return np.array([-v[1], v[0], 0.0])
        dA, dB = perp(C - B), perp(C - A)
        M = np.array([[dA[0], -dB[0]], [dA[1], -dB[1]]])
        ts = np.linalg.solve(M, (B - A)[:2])
        H = A + ts[0] * dA
        dotH = Dot(H, color=RED, radius=0.08)
        hlb = MathTex("H", font_size=28, color=RED).next_to(dotH, UR, buff=0.1)
        capH = Text("All three meet at orthocenter H", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.9
        self.play(FadeOut(capC), FadeIn(dotH), Write(hlb), FadeIn(capH), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        note = Text("For acute triangles, H lies inside the triangle", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.8
        self.play(FadeOut(capH), FadeIn(note), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        self.play(FadeOut(VGroup(title, tri, lbl, altA, altB, altC, dotH, hlb, note)), run_time=0.4)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text("The three altitudes of any triangle concur at the orthocenter H.", font_size=22).next_to(kt, DOWN, buff=0.3)
        rt = 1.0
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - 0.4 - rt)
        self.wait(5)
