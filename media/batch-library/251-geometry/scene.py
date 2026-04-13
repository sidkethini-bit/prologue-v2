from manim import *
import numpy as np


class GenScene251(Scene):
    def construct(self):
        D = [6.91, 6.55, 4.6, 5.83, 6.26, 5.56, 5.68, 7.2] * 8
        title = Text("Isosceles Triangle Base Angles", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)

        A = UP * 1.5 + LEFT * 0.1
        B = DOWN * 1.1 + LEFT * 2.0
        C = DOWN * 1.1 + RIGHT * 2.0
        tri = Polygon(A, B, C, color=BLUE)
        tA = Text("A", font_size=22).next_to(A, UP, buff=0.1)
        tB = Text("B", font_size=22).next_to(B, DL, buff=0.1)
        tC = Text("C", font_size=22).next_to(C, DR, buff=0.1)
        tick_b = Line(B + 0.12 * UP, B + 0.12 * UP + 0.28 * RIGHT, stroke_width=3)
        tick_c = Line(C + 0.12 * UP, C + 0.12 * UP + 0.28 * LEFT, stroke_width=3)
        cap = Text("AB = AC (equal legs)", font_size=22).move_to(ORIGIN + DOWN * 2.35)
        main = VGroup(tri, tA, tB, tC, tick_b, tick_c, cap)
        rt = 1.0
        self.play(Create(tri), Write(tA), Write(tB), Write(tC), Create(tick_b), Create(tick_c), Write(cap), run_time=rt)
        self.wait(D[1] - rt)

        hdr = Text("Statement", font_size=24, color=YELLOW).move_to(LEFT * 3.2 + UP * 0.35)
        hdr2 = Text("Reason", font_size=24, color=YELLOW).move_to(RIGHT * 3.2 + UP * 0.35)
        r1a = Text("AB = AC", font_size=22).move_to(LEFT * 3.2 + DOWN * 0.35)
        r1b = Text("Given", font_size=22).move_to(RIGHT * 3.2 + DOWN * 0.35)
        tbl1 = VGroup(hdr, hdr2, r1a, r1b)
        rt = 0.9
        self.play(FadeOut(main), Write(tbl1), run_time=rt)
        self.wait(D[2] - rt)

        Dpt = (B + C) / 2
        med = Line(A, Dpt, color=YELLOW)
        tD = Text("D", font_size=22).next_to(Dpt, DOWN, buff=0.12)
        r2a = Text("Draw median AD", font_size=22).move_to(LEFT * 3.2 + DOWN * 0.35)
        r2b = Text("Construction", font_size=22).move_to(RIGHT * 3.2 + DOWN * 0.35)
        main = VGroup(tri, tA, tB, tC, tick_b, tick_c, med, tD, hdr, hdr2, r2a, r2b)
        rt = 1.0
        self.play(FadeOut(tbl1), Create(tri), Write(tA), Write(tB), Write(tC), Create(tick_b), Create(tick_c), Write(hdr), Write(hdr2), Create(med), Write(tD), Write(r2a), Write(r2b), run_time=rt)
        self.wait(D[3] - rt)

        r3a = Text("Triangle ABD congruent ACD", font_size=22).move_to(LEFT * 3.0 + DOWN * 0.35)
        r3b = Text("SSS (BD = DC, AD shared)", font_size=22).move_to(RIGHT * 3.0 + DOWN * 0.35)
        main2 = VGroup(main, r3a, r3b)
        rt = 0.85
        self.play(FadeOut(r2a), FadeOut(r2b), Write(r3a), Write(r3b), run_time=rt)
        self.wait(D[4] - rt)

        r4a = Text("Angle B equals Angle C", font_size=22).move_to(LEFT * 3.0 + DOWN * 1.15)
        r4b = Text("CPCTC", font_size=22).move_to(RIGHT * 3.0 + DOWN * 1.15)
        rt = 0.85
        self.play(Write(r4a), Write(r4b), run_time=rt)
        self.wait(D[5] - rt)

        ang_b = ArcBetweenPoints(B + 0.35 * (A - B) / np.linalg.norm(A - B), B + 0.35 * (C - B) / np.linalg.norm(C - B), radius=0.35, color=GREEN)
        ang_c = ArcBetweenPoints(C + 0.35 * (A - C) / np.linalg.norm(A - C), C + 0.35 * (B - C) / np.linalg.norm(B - C), radius=0.35, color=GREEN)
        hi = Text("Base angles highlighted", font_size=22, color=GREEN).move_to(DOWN * 2.4)
        rt = 1.0
        self.play(FadeOut(r3a), FadeOut(r3b), FadeOut(r4a), FadeOut(r4b), FadeOut(hdr), FadeOut(hdr2), Create(ang_b), Create(ang_c), Write(hi), run_time=rt)
        self.wait(D[6] - rt)

        prev = VGroup(title, main2, ang_b, ang_c, hi)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text("Median from apex makes congruent triangles; CPCTC gives equal base angles.", font_size=22)
        rt = 1.0
        self.play(FadeOut(prev), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
