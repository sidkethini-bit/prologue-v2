from manim import *
import numpy as np


class GenScene88(Scene):
    def construct(self):
        D = [7.05, 7.51, 8.28, 7.1, 8.47, 6.52, 8.3, 8.42] * 8
        title = Text("Complementary, supplementary, vertical angles", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)
        O = ORIGIN + DOWN * 0.2
        r0 = RIGHT * 2.2
        r1 = (np.cos(np.radians(30)) * RIGHT + np.sin(np.radians(30)) * UP) * 2.2
        r2 = UP * 2.2
        Lh = Line(O - r0, O + r0, color=WHITE)
        L30 = Line(O, O + r1, color=BLUE)
        L90 = Line(O, O + r2, color=GREEN)
        a30 = Arc(radius=0.55, start_angle=0, angle=np.radians(30), arc_center=O, color=YELLOW)
        a60 = Arc(radius=0.7, start_angle=np.radians(30), angle=np.radians(60), arc_center=O, color=ORANGE)
        t30 = Text("30°", font_size=22).next_to(O + 0.45 * (np.cos(np.radians(15)) * RIGHT + np.sin(np.radians(15)) * UP), RIGHT, buff=0.05)
        t60 = Text("60°", font_size=22).next_to(O + 0.85 * (np.cos(np.radians(60)) * RIGHT + np.sin(np.radians(60)) * UP), UP, buff=0.05)
        eq = MathTex(r"30^\circ + 60^\circ = 90^\circ", font_size=28).to_edge(DOWN, buff=0.45)
        g = VGroup(Lh, L30, L90, a30, a60, t30, t60, eq)
        rt = 1.2
        self.play(Create(Lh), Create(L30), Create(L90), Create(a30), Create(a60), Write(t30), Write(t60), Write(eq), run_time=rt)
        self.wait(D[1] - rt)
        r50 = (np.cos(np.radians(50)) * RIGHT + np.sin(np.radians(50)) * UP) * 2.2
        Lb = Line(O - r0, O + r0, color=WHITE)
        L50 = Line(O, O + r50, color=BLUE)
        a50 = Arc(radius=0.55, start_angle=0, angle=np.radians(50), arc_center=O, color=YELLOW)
        a130 = Arc(radius=0.7, start_angle=np.radians(50), angle=np.radians(130), arc_center=O, color=ORANGE)
        u50 = Text("50°", font_size=22).next_to(O + 0.5 * (np.cos(np.radians(25)) * RIGHT + np.sin(np.radians(25)) * UP), UR, buff=0.02)
        u130 = Text("130°", font_size=22).next_to(O + 1.0 * (np.cos(np.radians(115)) * RIGHT + np.sin(np.radians(115)) * UP), UL, buff=0.02)
        eq2 = MathTex(r"50^\circ + 130^\circ = 180^\circ", font_size=28).to_edge(DOWN, buff=0.45)
        g2 = VGroup(Lb, L50, a50, a130, u50, u130, eq2)
        rt = 1.2
        self.play(FadeOut(g), Create(Lb), Create(L50), Create(a50), Create(a130), Write(u50), Write(u130), Write(eq2), run_time=rt)
        self.wait(D[2] - rt)
        ang = 0.0
        v1 = np.array([np.cos(ang), np.sin(ang), 0.0]) * 2.3
        w1 = np.array([np.cos(np.radians(50)), np.sin(np.radians(50)), 0.0]) * 2.3
        L1 = Line(O - v1, O + v1, color=WHITE)
        L2 = Line(O - w1, O + w1, color=WHITE)
        arc1 = Arc(radius=0.5, start_angle=0, angle=np.radians(50), arc_center=O, color=YELLOW)
        arc2 = Arc(radius=0.55, start_angle=np.radians(50), angle=np.radians(130), arc_center=O, color=ORANGE)
        arc3 = Arc(radius=0.5, start_angle=PI, angle=np.radians(50), arc_center=O, color=YELLOW)
        arc4 = Arc(radius=0.55, start_angle=PI + np.radians(50), angle=np.radians(130), arc_center=O, color=ORANGE)
        p50a = O + 0.65 * (np.cos(np.radians(25)) * RIGHT + np.sin(np.radians(25)) * UP)
        p130a = O + 0.85 * (np.cos(np.radians(115)) * RIGHT + np.sin(np.radians(115)) * UP)
        p50b = O + 0.65 * (np.cos(np.radians(205)) * RIGHT + np.sin(np.radians(205)) * UP)
        p130b = O + 0.85 * (np.cos(np.radians(295)) * RIGHT + np.sin(np.radians(295)) * UP)
        la = Text("50°", font_size=22).next_to(p50a, UR, buff=0.02)
        lb_ = Text("130°", font_size=22).next_to(p130a, UL, buff=0.02)
        lc = Text("50°", font_size=22).next_to(p50b, DL, buff=0.02)
        ld = Text("130°", font_size=22).next_to(p130b, DR, buff=0.02)
        gv = VGroup(L1, L2, arc1, arc2, arc3, arc4, la, lb_, lc, ld)
        rt = 1.3
        self.play(FadeOut(g2), Create(L1), Create(L2), Create(arc1), Create(arc2), Create(arc3), Create(arc4), Write(la), Write(lb_), Write(lc), Write(ld), run_time=rt)
        self.wait(D[3] - rt)
        cap = Text("Opposite (vertical) angles are equal: 50° with 50°, 130° with 130°", font_size=22).to_edge(DOWN, buff=0.35)
        rt = 1.0
        self.play(Write(cap), run_time=rt)
        self.wait(D[4] - rt)
        cap2 = MathTex(r"\text{Vertical pairs: }50^\circ \leftrightarrow 50^\circ,\ 130^\circ \leftrightarrow 130^\circ", font_size=24).to_edge(DOWN, buff=0.35)
        rt = 1.0
        self.play(FadeOut(cap), Write(cap2), run_time=rt)
        self.wait(D[5] - rt)
        cap3 = Text("Complements sum to 90°; supplements to 180°; vertical angles match in pairs.", font_size=22).to_edge(DOWN, buff=0.35)
        rt = 0.9
        self.play(FadeOut(cap2), Write(cap3), run_time=rt)
        self.wait(D[6] - rt)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text(
            "Label every angle: complementary 30° and 60°, supplementary 50° and 130°,\nvertical angles repeat across the intersection.",
            font_size=22,
        )
        rt = 1.0
        self.play(FadeOut(gv), FadeOut(cap3), FadeOut(title), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
