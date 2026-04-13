from manim import *
import numpy as np


class GenScene89(Scene):
    def construct(self):
        D = [6.07, 7.12, 7.58, 10.03, 8.76, 8.61, 10.58, 9.07] * 8
        i = 0
        title = Text("Parallel Lines Cut by a Transversal", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        L1 = Line(LEFT * 5 + UP * 1.0, RIGHT * 5 + UP * 1.0, color=BLUE, stroke_width=3)
        L2 = Line(LEFT * 5 + DOWN * 1.0, RIGHT * 5 + DOWN * 1.0, color=BLUE, stroke_width=3)
        arr1 = VGroup(
            Triangle(fill_color=BLUE, fill_opacity=1, stroke_width=0).scale(0.1).move_to(L1.get_center() + RIGHT * 0.5).rotate(-PI / 2),
            Triangle(fill_color=BLUE, fill_opacity=1, stroke_width=0).scale(0.1).move_to(L2.get_center() + RIGHT * 0.5).rotate(-PI / 2),
        )
        cap = Text("Two parallel lines", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.9
        self.play(Create(L1), Create(L2), FadeIn(arr1), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        T = Line(LEFT * 1.5 + DOWN * 2.5, RIGHT * 1.5 + UP * 2.5, color=ORANGE, stroke_width=3)
        P1 = np.array([T.point_from_proportion(0.35)])
        P2 = np.array([T.point_from_proportion(0.65)])
        cap2 = Text("A transversal crosses both, creating eight angles", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.9
        self.play(FadeOut(cap), Create(T), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        ang = T.get_angle()
        def intersect_lines(p1, p2, p3, p4):
            d1 = p2 - p1
            d2 = p4 - p3
            cross = d1[0] * d2[1] - d1[1] * d2[0]
            t = ((p3[0] - p1[0]) * d2[1] - (p3[1] - p1[1]) * d2[0]) / cross
            return p1 + t * d1
        c1 = intersect_lines(L1.get_start(), L1.get_end(), T.get_start(), T.get_end())
        c2 = intersect_lines(L2.get_start(), L2.get_end(), T.get_start(), T.get_end())

        a1 = Arc(radius=0.4, start_angle=ang + PI, angle=PI - ang, color=GREEN, stroke_width=4, arc_center=c1)
        a2 = Arc(radius=0.4, start_angle=ang, angle=-(PI - ang), color=GREEN, stroke_width=4, arc_center=c2)
        lb1 = Text("∠1", font_size=22, color=GREEN).next_to(a1, LEFT, buff=0.1)
        lb2 = Text("∠2", font_size=22, color=GREEN).next_to(a2, RIGHT, buff=0.1)
        eq = Text("∠1 = ∠2 (alternate interior)", font_size=22, color=GREEN).to_edge(DOWN, buff=0.3)
        rt = 1.0
        self.play(FadeOut(cap2), Create(a1), Create(a2), FadeIn(lb1), FadeIn(lb2), FadeIn(eq), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        b1 = Arc(radius=0.35, start_angle=0, angle=ang, color=RED, stroke_width=4, arc_center=c1)
        b2 = Arc(radius=0.35, start_angle=0, angle=ang, color=RED, stroke_width=4, arc_center=c2)
        lb3 = Text("∠3", font_size=22, color=RED).next_to(b1, RIGHT, buff=0.15).shift(UP * 0.1)
        lb4 = Text("∠4", font_size=22, color=RED).next_to(b2, RIGHT, buff=0.15).shift(UP * 0.1)
        eq2 = Text("∠3 = ∠4 (corresponding angles)", font_size=22, color=RED).to_edge(DOWN, buff=0.3)
        rt = 1.0
        self.play(FadeOut(VGroup(a1, a2, lb1, lb2, eq)), Create(b1), Create(b2), FadeIn(lb3), FadeIn(lb4), FadeIn(eq2), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        summary = Text("Alternate interior angles are equal.\nCorresponding angles are equal.", font_size=22).shift(DOWN * 0.2)
        rt = 0.9
        self.play(FadeOut(VGroup(b1, b2, lb3, lb4, eq2)), FadeIn(summary), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        extra = Text("Co-interior (same-side interior) angles are supplementary: sum = 180°", font_size=22).next_to(summary, DOWN, buff=0.3)
        rt = 0.8
        self.play(FadeIn(extra), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        self.play(FadeOut(VGroup(title, L1, L2, arr1, T, summary, extra)), run_time=0.4)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text("When parallel lines are cut by a transversal,\nalternate interior and corresponding angles are equal.", font_size=22).next_to(kt, DOWN, buff=0.3)
        rt = 1.0
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - 0.4 - rt)
        self.wait(5)
