from manim import *
import numpy as np


class GenScene91(Scene):
    def construct(self):
        D = [5.92, 6.07, 6.38, 6.52, 6.21, 6.93, 6.79, 7.72] * 8
        i = 0
        title = Text("Inscribed vs Central Angles", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.75
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        O = ORIGIN
        R = 1.55
        ang = np.deg2rad(80.0)
        Q = R * np.array([np.cos(ang), np.sin(ang), 0.0])
        P0 = R * RIGHT
        Pv = R * np.array([np.cos(np.deg2rad(220.0)), np.sin(np.deg2rad(220.0)), 0.0])
        circ = Circle(radius=R, color=BLUE, stroke_width=2.5).move_to(O)
        dO = Dot(O, color=YELLOW)
        dQ, dP0, dPv = Dot(Q, color=WHITE), Dot(P0, color=WHITE), Dot(Pv, color=WHITE)
        lOQ, lOP0 = Line(O, Q), Line(O, P0)
        cap = Text("Circle with center O; points on the rim trace arcs", font_size=22).shift(DOWN * 1.9)
        main = VGroup(circ, dO, dQ, dP0, dPv, lOQ, lOP0, cap)
        rt = 1.35
        self.play(Create(circ), FadeIn(dO), FadeIn(dQ), FadeIn(dP0), FadeIn(dPv), Create(lOQ), Create(lOP0), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        ca = Angle(lOQ, lOP0, radius=0.42, color=RED)
        t80 = Text("80°", font_size=22, color=RED).move_to(0.52 * (normalize(Q) + normalize(P0)))
        cap2 = Text("Central angle at O opening to the same arc measures 80 degrees", font_size=22).shift(DOWN * 1.9)
        main2 = VGroup(circ, dO, dQ, dP0, dPv, lOQ, lOP0, ca, t80, cap2)
        rt = 0.35
        self.play(FadeOut(cap), run_time=rt)
        r0 = rt
        rt = 1.2
        self.play(Create(ca), FadeIn(t80), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        lPQ, lPP0 = Line(Pv, Q), Line(Pv, P0)
        ia = Angle(lPQ, lPP0, radius=0.32, other_angle=True, color=GREEN)
        t40 = Text("40°", font_size=22, color=GREEN).next_to(Pv, LEFT, buff=0.35)
        cap3 = Text("Inscribed angle at P uses the same arc from the circumference", font_size=22).shift(DOWN * 1.9)
        main3 = VGroup(main2, lPQ, lPP0, ia, t40, cap3)
        rt = 0.35
        self.play(FadeOut(cap2), run_time=rt)
        r0 = rt
        rt = 1.25
        self.play(Create(lPQ), Create(lPP0), Create(ia), FadeIn(t40), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rel = MathTex(r"\text{inscribed}=\tfrac12\times\text{central}", font_size=26).shift(UP * 0.35)
        cap4 = Text("Here 40° equals one half of 80° for the same intercepted arc", font_size=22).shift(DOWN * 1.9)
        main4 = VGroup(circ, dO, dQ, dP0, dPv, lOQ, lOP0, ca, t80, lPQ, lPP0, ia, t40, rel, cap4)
        rt = 0.35
        self.play(FadeOut(cap3), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(Write(rel), FadeIn(cap4), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        note = Text("Labels sit near their vertices to stay readable and separated", font_size=22).shift(UP * 0.05)
        main5 = VGroup(note)
        rt = 0.35
        self.play(FadeOut(VGroup(main4)), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(note), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        pic = Text("Any inscribed angle on that arc stays half of the central angle", font_size=22).shift(UP * 0.05)
        main6 = VGroup(pic)
        rt = 0.35
        self.play(FadeOut(main5), run_time=rt)
        r0 = rt
        rt = 1.0
        self.play(FadeIn(pic), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, main6)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "A central angle equals its intercepted arc’s measure.\nAn inscribed angle on the same arc is half of that central angle.",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.1
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
