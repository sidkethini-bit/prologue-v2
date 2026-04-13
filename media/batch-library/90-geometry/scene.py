from manim import *
import numpy as np


class GenScene90(Scene):
    def construct(self):
        D = [7.29, 7.1, 6.81, 6.76, 6.86, 7.48, 7.44, 9.12] * 8
        i = 0
        title = Text("Triangle Congruence: SSS, SAS, ASA", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.75
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        def tri_lines(scale, shift):
            p = scale * np.array([[-1.0, -0.6, 0.0], [1.0, -0.6, 0.0], [0.0, 0.9, 0.0]]) + shift
            return VGroup(Line(p[0], p[1], stroke_width=4), Line(p[1], p[2], stroke_width=4), Line(p[2], p[0], stroke_width=4)), p

        T1, _ = tri_lines(1.0, LEFT * 1.35 + DOWN * 0.05)
        T1[0].set_color(BLUE)
        T1[1].set_color(GREEN)
        T1[2].set_color(RED)
        T2, _ = tri_lines(1.0, RIGHT * 1.35 + DOWN * 0.05)
        T2[0].set_color(BLUE)
        T2[1].set_color(GREEN)
        T2[2].set_color(RED)
        cap = Text("SSS: three sides match by color → congruent", font_size=22).shift(DOWN * 1.95)
        main = VGroup(T1, T2, cap)
        rt = 1.35
        self.play(Create(T1), Create(T2), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        rt = 0.45
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        p = np.array([[-1.0, -0.6, 0.0], [1.0, -0.6, 0.0], [0.2, 0.95, 0.0]])
        L = VGroup(Line(p[0], p[1], color=BLUE, stroke_width=4), Line(p[1], p[2], color=GREEN, stroke_width=4), Line(p[2], p[0], color=WHITE, stroke_width=3)).shift(LEFT * 1.15)
        ag = Angle(Line(p[1], p[0]), Line(p[1], p[2]), radius=0.24, color=YELLOW).shift(LEFT * 1.15)
        Lb = L.copy().shift(RIGHT * 2.25 + UP * 0.08)
        agb = Angle(Line(p[1], p[0]), Line(p[1], p[2]), radius=0.24, color=YELLOW).shift(RIGHT * 1.1 + UP * 0.08)
        cap2 = Text("SAS: two sides plus included yellow angle match", font_size=22).shift(DOWN * 1.95)
        rt = 1.4
        self.play(Create(L), Create(ag), Create(Lb), Create(agb), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        main2 = VGroup(L, ag, Lb, agb, cap2)
        rt = 0.45
        self.play(FadeOut(main2), run_time=rt)
        r0 = rt
        q = np.array([[-1.0, -0.55, 0.0], [1.0, -0.55, 0.0], [0.0, 0.9, 0.0]])
        Tr = VGroup(Line(q[0], q[1], color=WHITE, stroke_width=4), Line(q[1], q[2], color=GREEN, stroke_width=3), Line(q[2], q[0], color=BLUE, stroke_width=3)).shift(LEFT * 1.15)
        a1 = Angle(Line(q[0], q[2]), Line(q[0], q[1]), radius=0.22, color=ORANGE).shift(LEFT * 1.15)
        a2 = Angle(Line(q[2], q[1]), Line(q[2], q[0]), radius=0.22, color=TEAL).shift(LEFT * 1.15)
        Trb = Tr.copy().shift(RIGHT * 2.25 + UP * 0.05)
        a1b = Angle(Line(q[0], q[2]), Line(q[0], q[1]), radius=0.22, color=ORANGE).shift(RIGHT * 1.1 + UP * 0.05)
        a2b = Angle(Line(q[2], q[1]), Line(q[2], q[0]), radius=0.22, color=TEAL).shift(RIGHT * 1.1 + UP * 0.05)
        cap3 = Text("ASA: two angles (orange, teal) with included white side match", font_size=22).shift(DOWN * 1.95)
        rt = 1.4
        self.play(Create(Tr), Create(a1), Create(a2), Create(Trb), Create(a1b), Create(a2b), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        sumt = Text("Fade everything between tests so no ghost triangles remain", font_size=22).shift(UP * 0.05)
        rt = 0.45
        self.play(FadeOut(VGroup(Tr, a1, a2, Trb, a1b, a2b, cap3)), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(sumt), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        ordt = Text("SAS insists on the included angle; ASA insists on the included side", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(sumt), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(ordt), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        fin = Text("Overlay the matching pieces mentally: congruent means perfect superposition", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(ordt), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(fin), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, fin)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "SSS, SAS, and ASA guarantee congruent triangles when matching parts align.\nUse color cues and full FadeOuts between demos to avoid stray overlays.",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.1
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
