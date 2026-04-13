from manim import *
import numpy as np


class GenScene256(Scene):
    def construct(self):
        D = [8.44, 6.74, 8.95, 6.86, 8.8, 7.94, 6.79, 7.75] * 8
        i = 0
        main = VGroup()
        title = Text("SOH-CAH-TOA: Right Triangle Trig", font_size=28, color=GOLD).to_edge(UP)
        rt = 1.0
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        opp, adj = 1.2, 1.2 * np.sqrt(3)
        C = np.array([0.4, -0.85, 0.0])
        A, B = C + np.array([-adj, 0, 0]), C + np.array([0, 1.2, 0])
        eAB, eBC, eCA = Line(A, B), Line(B, C), Line(C, A)
        tri = VGroup(eAB, eBC, eCA).set_stroke(WHITE, 3)
        ra = RightAngle(Line(C, A), Line(C, B), length=0.22, color=GRAY)
        ang = Angle(Line(A, C), Line(A, B), radius=0.45, color=YELLOW)
        th = MathTex(r"\theta=30^\circ", font_size=26, color=YELLOW).next_to(A, LEFT, buff=0.12)
        vtx = VGroup(MathTex("A", font_size=26).next_to(A, DL, buff=0.06), MathTex("B", font_size=26).next_to(B, UP, buff=0.06), MathTex("C", font_size=26).next_to(C, DR, buff=0.06))
        main = VGroup(tri, ra, ang, th, vtx).shift(UP * 0.2)
        rt = 1.7
        self.play(Create(tri), Create(ra), Create(ang), Write(th), Write(vtx), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        sopp = MathTex(r"\text{opp}=BC=3", font_size=24, color=RED).next_to(eBC, RIGHT, buff=0.1)
        sadj = MathTex(r"\text{adj}=AC=3\sqrt{3}", font_size=24, color=GREEN).next_to(eCA, DOWN, buff=0.1)
        shyp = MathTex(r"\text{hyp}=AB=6", font_size=24, color=BLUE).next_to(eAB, LEFT, buff=0.1)
        main = VGroup(tri, ra, ang, th, vtx, sopp, sadj, shyp).shift(UP * 0.2)
        rt = 1.5
        self.play(Create(tri), Create(ra), Create(ang), Write(th), Write(vtx), Write(sopp), Write(sadj), Write(shyp), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        s1 = MathTex(r"\sin\theta=\frac{\text{opp}}{\text{hyp}}=\frac{3}{6}=\frac{1}{2}", font_size=26).shift(DOWN * 1.9)
        main = VGroup(tri, ra, ang, th, vtx, sopp, sadj, shyp, s1).shift(UP * 0.2)
        rt = 1.4
        self.play(Create(tri), Create(ra), Create(ang), Write(th), Write(vtx), Write(sopp), Write(sadj), Write(shyp), Write(s1), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        s2 = MathTex(r"\cos\theta=\frac{\text{adj}}{\text{hyp}}=\frac{3\sqrt{3}}{6}=\frac{\sqrt{3}}{2}", font_size=26).shift(DOWN * 1.9)
        main = VGroup(tri, ra, ang, th, vtx, sopp, sadj, shyp, s2).shift(UP * 0.2)
        rt = 1.4
        self.play(Create(tri), Create(ra), Create(ang), Write(th), Write(vtx), Write(sopp), Write(sadj), Write(shyp), Write(s2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        s3 = MathTex(r"\tan\theta=\frac{3}{3\sqrt{3}}=\frac{\sqrt{3}}{3}", font_size=26).shift(DOWN * 1.9)
        main = VGroup(tri, ra, ang, th, vtx, sopp, sadj, shyp, s3).shift(UP * 0.2)
        rt = 1.4
        self.play(Create(tri), Create(ra), Create(ang), Write(th), Write(vtx), Write(sopp), Write(sadj), Write(shyp), Write(s3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        mem = Text("SOH · CAH · TOA  →  sine, cosine, tangent", font_size=22).shift(DOWN * 1.95)
        main = VGroup(tri, ra, ang, th, vtx, mem).shift(UP * 0.2)
        rt = 1.2
        self.play(Create(tri), Create(ra), Create(ang), Write(th), Write(vtx), FadeIn(mem), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.5
        self.play(FadeOut(VGroup(title, main)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text("θ at A, right angle at C: opposite BC, adjacent AC, hypotenuse AB.", font_size=22).next_to(kt, DOWN, buff=0.4)
        rt = 1.0
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
