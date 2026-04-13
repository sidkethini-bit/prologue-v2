from manim import *
import numpy as np


class LawOfSinesScaledSyncedScene(Scene):
    D = [5.280, 7.704, 7.848, 7.272, 7.248, 7.488, 7.944, 7.800, 7.344, 7.608]

    def construct(self):
        d = self.D
        S = 0.55

        # seg 0
        t0 = Text("Law of sines", font_size=44, color=GOLD).to_edge(UP, buff=0.4)
        s0 = Text("Side lengths tied to opposite angles", font_size=26, color=WHITE)
        s0.next_to(t0, DOWN, buff=0.35)
        self.play(Write(t0), run_time=1.5)
        self.play(FadeIn(s0), run_time=1.0)
        self.wait(d[0] - 2.5)
        self.play(FadeOut(t0), FadeOut(s0), run_time=S)

        # Triangle in standard position (coords for nice angles)
        def tri(scale=1.0):
            p0 = scale * np.array([-1.2, -0.9, 0.0])
            p1 = scale * np.array([1.4, -0.9, 0.0])
            p2 = scale * np.array([0.2, 1.15, 0.0])
            return p0, p1, p2

        s = 1.85
        p0, p1, p2 = tri(s)
        tri_m = Polygon(p0, p1, p2, color=WHITE, stroke_width=3)
        A = Dot(p2, radius=0.06, color=YELLOW)
        B = Dot(p0, radius=0.06, color=YELLOW)
        C = Dot(p1, radius=0.06, color=YELLOW)
        la = MathTex("a", font_size=34, color=RED).next_to(Line(p1, p2).get_center(), RIGHT, buff=0.15)
        lb = MathTex("b", font_size=34, color=GREEN).next_to(Line(p0, p2).get_center(), LEFT, buff=0.15)
        lc = MathTex("c", font_size=34, color=BLUE).next_to(Line(p0, p1).get_center(), DOWN, buff=0.2)
        lA = MathTex("A", font_size=30, color=RED).next_to(p2, UP, buff=0.2)
        lB = MathTex("B", font_size=30, color=GREEN).next_to(p0, LEFT, buff=0.15)
        lC = MathTex("C", font_size=30, color=BLUE).next_to(p1, RIGHT, buff=0.15)

        # seg 1
        self.play(Create(tri_m), run_time=1.6)
        self.play(FadeIn(A), FadeIn(B), FadeIn(C), run_time=0.6)
        self.wait(d[1] - 2.2)
        self.play(FadeOut(A), FadeOut(B), FadeOut(C), run_time=S)

        # seg 2 — labels
        self.play(Write(la), Write(lb), Write(lc), run_time=1.8)
        self.play(Write(lA), Write(lB), Write(lC), run_time=1.5)
        self.wait(d[2] - 3.3)
        self.play(FadeOut(lA), FadeOut(lB), FadeOut(lC), run_time=S)

        # seg 3 — law statement
        law = MathTex(r"\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}", font_size=34).to_edge(DOWN, buff=0.45)
        self.play(Write(law), run_time=2.2)
        self.wait(d[3] - 2.2)
        self.play(FadeOut(law), run_time=S)

        # seg 4 — uniform scale
        cap4 = Text("Scale the triangle uniformly — angles stay put", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.38)
        self.play(Write(cap4), run_time=1.4)
        p0b, p1b, p2b = tri(s * 1.35)
        tri_big = Polygon(p0b, p1b, p2b, color=WHITE, stroke_width=3)
        self.play(Transform(tri_m, tri_big), run_time=1.8)
        self.wait(d[4] - 1.4 - 1.8)
        self.play(FadeOut(cap4), run_time=S)

        # seg 5 — sides scale, sines unchanged
        cap5 = Text("Each side grows; sines of angles do not change", font_size=22, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap5), run_time=1.6)
        self.wait(d[5] - 1.6)
        self.play(FadeOut(cap5), run_time=S)

        # seg 6 — ratio locked
        cap6 = Text("So side over sine stays the same — one constant ratio", font_size=22, color=GOLD).to_edge(DOWN, buff=0.32)
        self.play(Write(cap6), run_time=1.9)
        self.wait(d[6] - 1.9)
        self.play(FadeOut(cap6), run_time=S)

        # seg 7 — deform hint
        cap7 = Text("Changing an angle forces the sides to rebalance", font_size=22, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap7), run_time=1.8)
        p0c, p1c, p2c = tri(s * 1.35)
        p2c = p2c + np.array([0.35, 0.15, 0])
        tri_skew = Polygon(p0c, p1c, p2c, color=ORANGE, stroke_width=3)
        self.play(Transform(tri_m, tri_skew), run_time=1.5)
        self.wait(d[7] - 1.8 - 1.5)
        self.play(FadeOut(cap7), run_time=S)

        # seg 8 — solving
        cap8 = Text("Fix one side–angle pair, then read off the rest", font_size=22, color=BLUE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap8), run_time=1.6)
        self.wait(d[8] - 1.6)
        self.play(FadeOut(cap8), run_time=S)

        # seg 9
        self.play(FadeOut(la), FadeOut(lb), FadeOut(lc), run_time=0.4)
        take = Text("Similar triangles keep a / sin A constant", font_size=28, color=GOLD).move_to(UP * 0.2)
        self.play(Write(take), run_time=1.5)
        self.wait(d[9] - 0.4 - 1.5 - 0.75)
        self.play(FadeOut(take), FadeOut(tri_m), run_time=0.75)
