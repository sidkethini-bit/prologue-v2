from manim import *
import numpy as np


class GeometricMeanAltitudeScene(Scene):
    D = [7.63, 9.48, 5.88, 11.85, 13.46, 12.62, 5.68, 10.39] * 8

    def construct(self):
        d = self.D

        title = Text("Geometric Mean in Right Triangles", font_size=32, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        intro = Text("The altitude to the hypotenuse creates powerful mean relationships.",
                      font_size=22).next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(intro), run_time=0.8)
        self.wait(d[0] - 1.8)

        self.play(FadeOut(intro), run_time=0.3)

        A = np.array([-2.5, -1.5, 0])
        B = np.array([2.5, -1.5, 0])
        C = np.array([-2.5 + 1.8, -1.5 + 2.4, 0])

        tri = Polygon(A, B, C, color=WHITE, stroke_width=2.5)
        a_lbl = MathTex("A", font_size=28).next_to(A, DL, buff=0.1)
        b_lbl = MathTex("B", font_size=28).next_to(B, DR, buff=0.1)
        c_lbl = MathTex("C", font_size=28).next_to(C, UP, buff=0.1)

        ca_dir = A - C
        cb_dir = B - C
        ca_unit = ca_dir / np.linalg.norm(ca_dir)
        cb_unit = cb_dir / np.linalg.norm(cb_dir)
        sq_size = 0.2
        sq_pts = [C, C + sq_size * ca_unit, C + sq_size * ca_unit + sq_size * cb_unit, C + sq_size * cb_unit]
        right_angle = Polygon(*sq_pts, color=YELLOW, stroke_width=2, fill_opacity=0)

        tri_grp = VGroup(tri, a_lbl, b_lbl, c_lbl, right_angle)
        tri_grp.shift(LEFT * 0.8)
        self.play(Create(tri), Write(a_lbl), Write(b_lbl), Write(c_lbl), Create(right_angle), run_time=1.2)
        caption = Text("Right triangle: angle C = 90 degrees, legs 3 and 4, hypotenuse 5.",
                        font_size=22).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(caption), run_time=0.5)
        self.wait(d[1] - 1.7)

        self.play(FadeOut(caption), run_time=0.3)
        AB = B - A
        AC = C - A
        t = np.dot(AC, AB) / np.dot(AB, AB)
        D_pt = A + t * AB
        alt = DashedLine(C + LEFT * 0.8, D_pt + LEFT * 0.8, color=YELLOW, stroke_width=2)
        d_dot = Dot(D_pt + LEFT * 0.8, color=YELLOW, radius=0.05)
        d_lbl = MathTex("D", font_size=26, color=YELLOW).next_to(D_pt + LEFT * 0.8, DOWN, buff=0.15)
        self.play(Create(alt), FadeIn(d_dot), Write(d_lbl), run_time=0.8)
        self.wait(d[2] - 0.8)

        A_s = A + LEFT * 0.8
        B_s = B + LEFT * 0.8
        C_s = C + LEFT * 0.8
        D_s = D_pt + LEFT * 0.8
        p_mid = (A_s + D_s) / 2
        q_mid = (D_s + B_s) / 2
        h_mid = (C_s + D_s) / 2
        p_lbl = MathTex("p", font_size=26, color=TEAL).next_to(p_mid, DOWN, buff=0.12)
        q_lbl = MathTex("q", font_size=26, color=TEAL).next_to(q_mid, DOWN, buff=0.12)
        h_lbl = MathTex("h", font_size=26, color=YELLOW).next_to(h_mid, LEFT, buff=0.15)
        self.play(Write(p_lbl), Write(q_lbl), Write(h_lbl), run_time=0.8)
        vals = Text("p = 1.8,  q = 3.2,  h = 2.4,  c = 5",
                     font_size=22).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(vals), run_time=0.6)
        self.wait(d[3] - 1.4)

        self.play(FadeOut(vals), run_time=0.3)
        formulas = VGroup(
            MathTex(r"h^2 = p \cdot q", font_size=30),
            MathTex(r"h = \sqrt{p \cdot q}", font_size=30, color=YELLOW),
            MathTex(r"= \sqrt{1.8 \times 3.2} = 2.4\;\checkmark", font_size=26),
        ).arrange(DOWN, buff=0.2).shift(RIGHT * 3.5 + UP * 0.5)
        self.play(Write(formulas), run_time=1.2)
        self.wait(d[4] - 1.2)

        self.play(FadeOut(formulas), run_time=0.3)
        leg_forms = VGroup(
            MathTex(r"a = \sqrt{p \cdot c} = \sqrt{1.8 \times 5} = 3\;\checkmark", font_size=26),
            MathTex(r"b = \sqrt{q \cdot c} = \sqrt{3.2 \times 5} = 4\;\checkmark", font_size=26),
        ).arrange(DOWN, buff=0.2).shift(RIGHT * 3.5 + DOWN * 0.2)
        self.play(Write(leg_forms), run_time=1.0)
        self.wait(d[5] - 1.0)

        summary = Text("All three geometric mean relationships verified!",
                         font_size=22).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(summary), run_time=0.6)
        self.wait(d[6] - 0.6)

        everything = VGroup(tri, a_lbl, b_lbl, c_lbl, right_angle, alt, d_dot, d_lbl,
                            p_lbl, q_lbl, h_lbl, leg_forms, summary, title)
        self.play(FadeOut(everything), run_time=0.5)
        kt = Text("Key Takeaway", font_size=36, color=GOLD).to_edge(UP)
        body = VGroup(
            MathTex(r"h = \sqrt{p \cdot q}", font_size=34, color=YELLOW),
            Text("The altitude to the hypotenuse is the geometric\nmean of the two segments it creates.",
                 font_size=22),
        ).arrange(DOWN, buff=0.3).next_to(kt, DOWN, buff=0.5)
        self.play(Write(kt), Write(body[0]), FadeIn(body[1]), run_time=1.2)
        self.wait(d[7] - 1.2)
        self.wait(5)
