from manim import *
import numpy as np


class GenScene27(Scene):
    def construct(self):
        D = [7.2, 6.09, 8.42, 6.31, 8.01, 6.88, 7.65, 9.0] * 8
        i = 0
        title = Text("Triangle Similarity: Scaling", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.75
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        A, B, C = np.array([-1.6, -0.35, 0.0]), np.array([1.2, -0.35, 0.0]), np.array([-0.2, 1.25, 0.0])
        t1 = Polygon(A, B, C, color=BLUE, stroke_width=3)
        l1 = MathTex(r"AB{=}2", font_size=22, color=WHITE).next_to(Line(A, B).get_center(), DOWN, 0.15)
        l2 = MathTex(r"BC{=}2", font_size=22).next_to(Line(B, C).get_center(), UR, 0.1)
        l3 = MathTex(r"CA{=}2", font_size=22).next_to(Line(C, A).get_center(), UL, 0.1)
        cap = Text("Triangle ABC with labeled congruent sides (example lengths)", font_size=22).shift(DOWN * 1.85)
        main = VGroup(t1, l1, l2, l3, cap)
        rt = 1.4
        self.play(Create(t1), Write(l1), Write(l2), Write(l3), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        Gc = (A + B + C) / 3.0
        s = 2.0
        Ap, Bp, Cp = Gc + s * (A - Gc), Gc + s * (B - Gc), Gc + s * (C - Gc)
        t2 = Polygon(Ap, Bp, Cp, color=TEAL, stroke_width=3)
        ktxt = MathTex(r"k{=}2", font_size=26, color=YELLOW).shift(UP * 0.15)
        cap2 = Text("Similar triangle A'B'C' — every side doubled (scale factor k = 2)", font_size=22).shift(DOWN * 1.85)
        main2 = VGroup(t1, l1, l2, l3, t2, ktxt, cap2)
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        rt = 1.45
        self.play(Create(t1), Write(l1), Write(l2), Write(l3), Create(t2), Write(ktxt), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        ag1 = Angle(Line(B, A), Line(B, C), radius=0.28, color=GREEN)
        ag2 = Angle(Line(Bp, Ap), Line(Bp, Cp), radius=0.36, color=GREEN)
        eq = Text("Matching angles are equal (corresponding vertices)", font_size=22).shift(DOWN * 1.85)
        main3 = VGroup(t1, t2, l1, l2, l3, ktxt, ag1, ag2, cap2, eq)
        rt = 0.35
        self.play(FadeOut(VGroup(l1, l2, l3, ktxt, cap2)), run_time=rt)
        r0 = rt
        rt = 1.2
        self.play(Create(ag1), Create(ag2), FadeIn(eq), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        pr = MathTex(r"\frac{A'B'}{AB}=\frac{B'C'}{BC}=\frac{C'A'}{CA}=k{=}2", font_size=22).shift(UP * 0.05)
        cap3 = Text("Corresponding sides stay in the same ratio (here k = 2)", font_size=22).shift(DOWN * 1.85)
        main4 = VGroup(t1, t2, ag1, ag2, pr, cap3)
        rt = 0.35
        self.play(FadeOut(eq), run_time=rt)
        r0 = rt
        rt = 1.15
        self.play(Write(pr), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        s2 = 0.5
        As, Bs, Cs = Gc + s2 * (A - Gc), Gc + s2 * (B - Gc), Gc + s2 * (C - Gc)
        ts = Polygon(As, Bs, Cs, color=MAROON, stroke_width=3)
        k2 = MathTex(r"k{=}0.5", font_size=26, color=YELLOW).shift(UP * 0.15)
        cap4 = Text("Scaling down by k = 0.5 halves each side; angles still match", font_size=22).shift(DOWN * 1.85)
        main5 = VGroup(t1, t2, ts, pr, k2, cap4)
        rt = 0.35
        self.play(FadeOut(VGroup(ag1, ag2, cap3)), run_time=rt)
        r0 = rt
        rt = 1.35
        self.play(FadeOut(pr), Create(ts), Write(k2), FadeIn(cap4), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        sumt = Text("Similarity ⇔ equal angles + proportional sides; scale k multiplies every side by k", font_size=22).shift(UP * 0.1)
        main6 = VGroup(sumt)
        rt = 0.35
        self.play(FadeOut(VGroup(t1, t2, ts, k2, cap4)), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(FadeIn(sumt), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, main6)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "Similar triangles have equal matching angles and proportional matching sides.\nScale up with k>1 or down with 0<k<1; ratios like A'B'/AB equal k.",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.1
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
