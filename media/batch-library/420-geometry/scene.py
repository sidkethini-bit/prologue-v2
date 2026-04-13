from manim import *
import numpy as np


class GenScene420(Scene):
    def construct(self):
        D = [7.17, 4.99, 7.48, 6.57, 6.91, 8.3, 7.0, 8.35] * 8
        i = 0
        title = Text("Chords and Distance from the Center", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.75
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        O = ORIGIN
        R = 1.65
        circ = Circle(radius=R, color=BLUE, stroke_width=2.5).move_to(O)
        dO = Dot(O, color=YELLOW)
        tO = MathTex("O", font_size=24).next_to(O, DL, 0.12)
        cap = Text("Circle with center O", font_size=22).shift(DOWN * 1.95)
        main = VGroup(circ, dO, tO, cap)
        rt = 1.2
        self.play(Create(circ), FadeIn(dO), Write(tO), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        angA, angB = np.deg2rad(140.0), np.deg2rad(40.0)
        A = R * np.array([np.cos(angA), np.sin(angA), 0.0])
        B = R * np.array([np.cos(angB), np.sin(angB), 0.0])
        chord = Line(A, B, color=GREEN, stroke_width=3)
        dA, dB = Dot(A), Dot(B)
        M = (A + B) / 2.0
        perp = DashedLine(O, M, color=YELLOW)
        rtri = RightAngle(Line(M, O), Line(M, A), length=0.12, color=WHITE)
        cap2 = Text("Chord AB; perpendicular from O bisects AB", font_size=22).shift(DOWN * 1.95)
        main2 = VGroup(circ, dO, tO, chord, dA, dB, perp, rtri, cap2)
        rt = 0.35
        self.play(FadeOut(cap), run_time=rt)
        r0 = rt
        rt = 1.35
        self.play(Create(chord), FadeIn(dA), FadeIn(dB), Create(perp), Create(rtri), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        angC, angD = np.deg2rad(-155.0), np.deg2rad(-25.0)
        C = R * np.array([np.cos(angC), np.sin(angC), 0.0])
        Dp = R * np.array([np.cos(angD), np.sin(angD), 0.0])
        chord2 = Line(C, Dp, color=TEAL, stroke_width=3)
        dC, dD = Dot(C), Dot(Dp)
        M2 = (C + Dp) / 2.0
        perp2 = DashedLine(O, M2, color=YELLOW)
        cap3 = Text("Equal chord CD with its perpendicular from O", font_size=22).shift(DOWN * 1.95)
        main3 = VGroup(circ, dO, tO, chord, dA, dB, perp, rtri, chord2, dC, dD, perp2, cap3)
        rt = 0.35
        self.play(FadeOut(cap2), run_time=rt)
        r0 = rt
        rt = 1.35
        self.play(Create(chord2), FadeIn(dC), FadeIn(dD), Create(perp2), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        eq = MathTex(r"AB=CD", font_size=26).shift(UP * 0.35)
        cap4 = Text("Matching lengths for the two chords", font_size=22).shift(DOWN * 1.95)
        main4 = VGroup(circ, dO, tO, chord, dA, dB, perp, rtri, chord2, dC, dD, perp2, eq, cap4)
        rt = 0.35
        self.play(FadeOut(cap3), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(Write(eq), FadeIn(cap4), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        form = MathTex(r"AB=CD\ \Rightarrow\ d(O,AB)=d(O,CD)", font_size=24).shift(UP * 0.05)
        cap5 = Text("Equal chords sit the same distance from the center", font_size=22).shift(DOWN * 1.95)
        main5 = VGroup(circ, dO, tO, chord, dA, dB, perp, rtri, chord2, dC, dD, perp2, eq, form, cap5)
        rt = 0.35
        self.play(FadeOut(cap4), run_time=rt)
        r0 = rt
        rt = 1.1
        self.play(Write(form), FadeIn(cap5), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        note = Text("Perpendicular from O bisects each chord; equal chords share the same center distance", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(VGroup(main5)), run_time=rt)
        r0 = rt
        rt = 1.0
        self.play(FadeIn(note), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, note)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "A radius perpendicular to a chord bisects it.\nEqual chord lengths imply equal distances from the center to those chords.",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.1
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
