from manim import *
import numpy as np


class CircleTangentTheoremsScene(Scene):
    D = [5.54, 8.42, 6.86, 11.28, 5.08, 16.77, 7.84, 9.72] * 8

    def construct(self):
        d = self.D

        title = Text("Circle Tangent Theorems", font_size=34, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        intro = Text("Two key properties of tangent lines to circles.",
                      font_size=24).next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(intro), run_time=0.8)
        self.wait(d[0] - 1.8)

        self.play(FadeOut(intro), run_time=0.3)
        O = ORIGIN + LEFT * 1.0
        r = 1.4
        circ = Circle(radius=r, color=WHITE).move_to(O)
        o_dot = Dot(O, color=WHITE)
        o_lbl = MathTex("O", font_size=28).next_to(o_dot, DL, buff=0.1)
        self.play(Create(circ), FadeIn(o_dot), Write(o_lbl), run_time=1.0)
        self.wait(d[1] - 1.0)

        T = O + RIGHT * r
        t_dot = Dot(T, color=YELLOW)
        t_lbl = MathTex("T", font_size=28, color=YELLOW).next_to(t_dot, UR, buff=0.1)
        radius_line = Line(O, T, color=BLUE, stroke_width=3)
        tangent = Line(T + DOWN * 1.8, T + UP * 1.8, color=GREEN, stroke_width=2)
        self.play(Create(radius_line), FadeIn(t_dot), Write(t_lbl), run_time=0.8)
        self.play(Create(tangent), run_time=0.6)
        self.wait(d[2] - 1.4)

        sq_size = 0.2
        ra = VGroup(
            Line(T + LEFT * sq_size, T + LEFT * sq_size + UP * sq_size, stroke_width=2, color=YELLOW),
            Line(T + UP * sq_size, T + LEFT * sq_size + UP * sq_size, stroke_width=2, color=YELLOW),
        )
        perp_text = MathTex(r"OT \perp \text{tangent}", font_size=30).to_edge(DOWN, buff=0.5)
        self.play(Create(ra), Write(perp_text), run_time=0.8)
        self.wait(d[3] - 0.8)

        self.play(FadeOut(VGroup(tangent, ra, perp_text, radius_line, t_dot, t_lbl)), run_time=0.5)

        P = np.array([3.5, 0, 0])
        p_dot = Dot(P, color=RED)
        p_lbl = MathTex("P", font_size=28, color=RED).next_to(p_dot, RIGHT, buff=0.1)
        self.play(FadeIn(p_dot), Write(p_lbl), run_time=0.6)
        self.wait(d[4] - 0.6)

        dist_OP = np.linalg.norm(P - O)
        alpha = np.arctan2(P[1] - O[1], P[0] - O[0])
        beta = np.arccos(r / dist_OP)
        T1 = O + r * np.array([np.cos(alpha + beta), np.sin(alpha + beta), 0])
        T2 = O + r * np.array([np.cos(alpha - beta), np.sin(alpha - beta), 0])

        t1_dot = Dot(T1, color=YELLOW)
        t2_dot = Dot(T2, color=YELLOW)
        t1_lbl = MathTex("T_1", font_size=26, color=YELLOW).next_to(T1, UL, buff=0.1)
        t2_lbl = MathTex("T_2", font_size=26, color=YELLOW).next_to(T2, DL, buff=0.1)
        tan1 = Line(P, T1, color=GREEN, stroke_width=2)
        tan2 = Line(P, T2, color=GREEN, stroke_width=2)
        r1_line = Line(O, T1, color=BLUE, stroke_width=1.5)
        r2_line = Line(O, T2, color=BLUE, stroke_width=1.5)
        ra1 = RightAngle(Line(T1, O), Line(T1, P), length=0.18, color=YELLOW)
        ra2 = RightAngle(Line(T2, O), Line(T2, P), length=0.18, color=YELLOW)
        self.play(Create(tan1), Create(tan2), Create(r1_line), Create(r2_line),
                  FadeIn(t1_dot), FadeIn(t2_dot),
                  Write(t1_lbl), Write(t2_lbl), run_time=1.2)
        self.play(Create(ra1), Create(ra2), run_time=0.5)
        eq_text = MathTex(r"PT_1 = PT_2", font_size=32, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(Write(eq_text), run_time=0.8)
        self.wait(d[5] - 2.5)

        self.play(FadeOut(eq_text), run_time=0.3)
        tl = np.sqrt(dist_OP**2 - r**2)
        nums = VGroup(
            MathTex(rf"r = {r}, \quad OP = {dist_OP:.1f}", font_size=28),
            MathTex(rf"PT = \sqrt{{OP^2 - r^2}} = \sqrt{{{dist_OP**2:.2f} - {r**2:.2f}}} \approx {tl:.2f}",
                    font_size=26),
        ).arrange(DOWN, buff=0.25).to_edge(DOWN, buff=0.4)
        self.play(Write(nums), run_time=1.0)
        self.wait(d[6] - 1.0)

        self.play(FadeOut(VGroup(circ, o_dot, o_lbl, p_dot, p_lbl,
                                  t1_dot, t2_dot, t1_lbl, t2_lbl,
                                  tan1, tan2, r1_line, r2_line, ra1, ra2,
                                  nums, title)), run_time=0.5)
        kt = Text("Key Takeaway", font_size=36, color=GOLD).to_edge(UP)
        body = Text("Tangent is perpendicular to the radius at contact.\n"
                     "Two tangents from an external point are equal.",
                     font_size=24).next_to(kt, DOWN, buff=0.5)
        self.play(Write(kt), FadeIn(body), run_time=1.2)
        self.wait(d[7] - 1.2)
        self.wait(5)
