from manim import *
import numpy as np


class GenScene457(Scene):
    def construct(self):
        D = [5.49, 6.93, 8.9, 5.49, 7.63, 5.97, 11.95, 7.48] * 8
        a, c = 2.5, 1.5
        b = float(np.sqrt(a * a - c * c))
        title = Text("Ellipse: two pins and a string", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)
        F1 = np.array([-c, 0.0, 0.0])
        F2 = np.array([c, 0.0, 0.0])
        pin1, pin2 = Dot(F1, color=RED), Dot(F2, color=RED)
        lf1 = Text("F1", font_size=22).next_to(pin1, DOWN, buff=0.15)
        lf2 = Text("F2", font_size=22).next_to(pin2, DOWN, buff=0.15)
        cap = Text("Foci at (±c, 0), c = 1.5", font_size=22).to_edge(DOWN, buff=0.35)
        rt = 1.0
        self.play(Create(pin1), Create(pin2), Write(lf1), Write(lf2), Write(cap), run_time=rt)
        self.wait(D[1] - rt)
        P = np.array([a, 0.0, 0.0])
        d = Dot(P, color=YELLOW)
        lp = Text("P", font_size=22).next_to(d, UP, buff=0.12)
        s1, s2 = Line(F1, P, color=GREEN), Line(P, F2, color=GREEN)
        cap2 = Text("Taut string: PF1 + PF2 = 2a = 5", font_size=22).to_edge(DOWN, buff=0.35)
        rt = 1.0
        self.play(FadeOut(cap), Create(s1), Create(s2), Create(d), Write(lp), Write(cap2), run_time=rt)
        self.wait(D[2] - rt)
        ell = Ellipse(width=2 * a, height=2 * b, color=BLUE)
        rt = 2.2
        self.play(FadeOut(cap2), Create(ell), run_time=rt)
        self.wait(D[3] - rt)
        d.move_to(ell.point_from_proportion(0))
        str1 = always_redraw(lambda: Line(F1, d.get_center(), color=GREEN, stroke_width=3))
        str2 = always_redraw(lambda: Line(d.get_center(), F2, color=GREEN, stroke_width=3))
        self.remove(s1, s2)
        self.add(str1, str2, d)
        rt = 2.4
        self.play(MoveAlongPath(d, ell), run_time=rt)
        self.wait(D[4] - rt)
        self.remove(str1, str2)
        diag = VGroup(ell, pin1, pin2, lf1, lf2, d, lp)
        note = MathTex(r"PF_1 + PF_2 = 2a", font_size=28).to_edge(DOWN, buff=0.4)
        rt = 0.9
        self.play(Write(note), run_time=rt)
        self.wait(D[5] - rt)
        rel = MathTex(r"b=\sqrt{a^2-c^2}=2.0", font_size=28).to_edge(DOWN, buff=0.4)
        rt = 0.9
        self.play(FadeOut(note), Write(rel), run_time=rt)
        self.wait(D[6] - rt)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text(
            "Pins at ±c and string length 2a trace an ellipse with b² = a² − c²;\nhere a = 2.5, c = 1.5, b = 2.0.",
            font_size=22,
        )
        rt = 1.0
        self.play(FadeOut(diag), FadeOut(rel), FadeOut(title), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
