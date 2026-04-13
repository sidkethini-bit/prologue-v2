from manim import *
import numpy as np


class GenScene416(Scene):
    def construct(self):
        D = [7.75, 8.16, 9.79, 7.24, 6.55, 7.7, 6.55, 6.79] * 8
        i = 0
        title = Text("Special Right Triangles", font_size=28, color=GOLD).to_edge(UP)
        rt = 1.0
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        s = 1.15
        P0, P1, P2 = np.array([-1.2, -0.7, 0.0]), np.array([-1.2 + s, -0.7, 0.0]), np.array([-1.2, -0.7 + s, 0.0])
        iso = VGroup(Line(P0, P1), Line(P0, P2), Line(P1, P2)).set_stroke(WHITE, 3)
        ra = RightAngle(Line(P0, P1), Line(P0, P2), length=0.18, color=GRAY)
        a1 = Angle(Line(P0, P2), Line(P0, P1), radius=0.32, color=YELLOW)
        a2 = Angle(Line(P1, P0), Line(P1, P2), radius=0.28, color=YELLOW)
        t45a = MathTex(r"45^\circ", font_size=22, color=YELLOW).next_to(P0, DR, buff=0.05)
        t45b = MathTex(r"45^\circ", font_size=22, color=YELLOW).next_to(P1, UL, buff=0.05)
        L1 = MathTex("1", font_size=24).next_to(Line(P0, P1), DOWN, buff=0.08)
        L2 = MathTex("1", font_size=24).next_to(Line(P0, P2), LEFT, buff=0.08)
        Lh = MathTex(r"\sqrt{2}", font_size=24).next_to(Line(P1, P2), UR, buff=0.05)
        cap = Text("45-45-90  →  leg : leg : hyp = 1 : 1 : √2", font_size=22).shift(UP * 1.55)
        main = VGroup(iso, ra, a1, a2, t45a, t45b, L1, L2, Lh, cap)
        rt = 1.8
        self.play(Create(iso), Create(ra), Create(a1), Create(a2), Write(t45a), Write(t45b), Write(L1), Write(L2), Write(Lh), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        a, b, c = np.array([0.9, -0.85, 0.0]), np.array([0.9 + np.sqrt(3) * 0.75, -0.85, 0.0]), np.array([0.9, -0.85 + 1.5, 0.0])
        tri = VGroup(Line(a, b), Line(a, c), Line(b, c)).set_stroke(WHITE, 3)
        ra2 = RightAngle(Line(a, b), Line(a, c), length=0.18, color=GRAY)
        ang30 = Angle(Line(a, b), Line(a, c), radius=0.4, color=ORANGE)
        ang60 = Angle(Line(b, a), Line(b, c), radius=0.35, color=ORANGE)
        t30 = MathTex(r"30^\circ", font_size=22, color=ORANGE).next_to(a, DR, buff=0.02)
        t60 = MathTex(r"60^\circ", font_size=22, color=ORANGE).next_to(b, UL, buff=0.02)
        s1 = MathTex("1", font_size=24).next_to(Line(a, c), LEFT, buff=0.08)
        s3 = MathTex(r"\sqrt{3}", font_size=24).next_to(Line(a, b), DOWN, buff=0.08)
        s2 = MathTex("2", font_size=24).next_to(Line(b, c), RIGHT, buff=0.08)
        cap2 = Text("30-60-90  →  short : long : hyp = 1 : √3 : 2", font_size=22).shift(UP * 1.55)
        main = VGroup(tri, ra2, ang30, ang60, t30, t60, s1, s3, s2, cap2)
        rt = 1.85
        self.play(Create(tri), Create(ra2), Create(ang30), Create(ang60), Write(t30), Write(t60), Write(s1), Write(s3), Write(s2), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        eq = MathTex(r"1^2+1^2=(\sqrt{2})^2", font_size=28).shift(UP * 0.35)
        main = VGroup(eq)
        rt = 1.1
        self.play(Write(eq), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        eq2 = MathTex(r"1^2+(\sqrt{3})^2=2^2", font_size=28).shift(UP * 0.35)
        main = VGroup(eq2)
        rt = 1.1
        self.play(Write(eq2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        txt = Text("Equal legs + right angle ⇒ both acute angles are 45°", font_size=22).shift(UP * 0.2)
        main = VGroup(txt)
        rt = 1.0
        self.play(FadeIn(txt), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        txt2 = Text("Short leg is opposite 30°; hypotenuse is twice the short leg.", font_size=22).shift(UP * 0.2)
        main = VGroup(txt2)
        rt = 1.05
        self.play(FadeIn(txt2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.5
        self.play(FadeOut(VGroup(title, main)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text("45-45-90 uses equal legs and ratio 1 : 1 : √2.\n30-60-90 uses 1 : √3 : 2 with the right angle between 1 and √3.", font_size=22).next_to(kt, DOWN, buff=0.35)
        rt = 1.05
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
