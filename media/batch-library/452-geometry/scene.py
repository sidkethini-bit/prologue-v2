from manim import *
import numpy as np


class GenScene452(Scene):
    def construct(self):
        D = [7.99, 8.01, 10.56, 8.64, 8.28, 8.73, 8.11, 9.45] * 8
        i = 0
        title = Text("Pythagorean Theorem: Water Proof", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        sc = 0.4
        A = np.array([-3 * sc, -2.4 * sc, 0])
        B = np.array([5 * sc, -2.4 * sc, 0])
        C = np.array([-3 * sc, 1.6 * sc, 0])
        tri = Polygon(A, B, C, color=WHITE, stroke_width=3)
        la = MathTex("a=3", font_size=22).next_to(Line(A, C), LEFT, buff=0.1)
        lb = MathTex("b=4", font_size=22).next_to(Line(A, B), DOWN, buff=0.1)
        lc = MathTex("c=5", font_size=22).next_to(Line(B, C).get_center(), UR, buff=0.1)
        sq_mark = Square(side_length=0.2, color=WHITE, stroke_width=2).move_to(A + np.array([0.1, 0.1, 0]))
        cap = Text("Right triangle with sides 3, 4, 5", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 1.0
        self.play(Create(tri), Write(la), Write(lb), Write(lc), Create(sq_mark), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        a_side = C - A
        sq_a = Square(side_length=np.linalg.norm(a_side) * 1.0, color=BLUE, fill_color=BLUE, fill_opacity=0.4, stroke_width=2)
        sq_a.next_to(Line(A, C), LEFT, buff=0.05)
        la2 = MathTex(r"a^2=9", font_size=22, color=BLUE).next_to(sq_a, LEFT, buff=0.1)
        cap2 = Text("Square on side a: area = 9", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.9
        self.play(FadeOut(cap), FadeIn(sq_a), Write(la2), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        b_side = B - A
        sq_b = Square(side_length=np.linalg.norm(b_side) * 1.0, color=TEAL, fill_color=TEAL, fill_opacity=0.4, stroke_width=2)
        sq_b.next_to(Line(A, B), DOWN, buff=0.05)
        lb2 = MathTex(r"b^2=16", font_size=22, color=TEAL).next_to(sq_b, DOWN, buff=0.1)
        cap3 = Text("Square on side b: area = 16", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.9
        self.play(FadeOut(cap2), FadeIn(sq_b), Write(lb2), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        hyp = B - C
        hyp_len = np.linalg.norm(hyp)
        sq_c = Square(side_length=hyp_len * 1.0, color=RED, fill_color=RED, fill_opacity=0.4, stroke_width=2)
        ang = np.arctan2(hyp[1], hyp[0])
        sq_c.rotate(ang)
        mid = (B + C) / 2
        perp = np.array([-hyp[1], hyp[0], 0]) / hyp_len
        sq_c.move_to(mid + perp * hyp_len * 0.5)
        lc2 = MathTex(r"c^2=25", font_size=22, color=RED).next_to(sq_c, UP, buff=0.1)
        cap4 = Text("Square on hypotenuse c: area = 25", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.9
        self.play(FadeOut(cap3), FadeIn(sq_c), Write(lc2), FadeIn(cap4), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        eq = MathTex(r"9 + 16 = 25 \;\Rightarrow\; a^2+b^2=c^2", font_size=26).shift(DOWN * 2.5)
        rt = 0.9
        self.play(FadeOut(cap4), Write(eq), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        verify = Text("The water in the two smaller squares exactly fills the largest", font_size=22).shift(DOWN * 2.5)
        rt = 0.8
        self.play(FadeOut(eq), FadeIn(verify), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        self.play(FadeOut(VGroup(title, tri, la, lb, lc, sq_mark, sq_a, la2, sq_b, lb2, sq_c, lc2, verify)), run_time=0.4)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text("In a right triangle, the area of the square on the hypotenuse\nequals the sum of the areas on the other two sides.", font_size=22).next_to(kt, DOWN, buff=0.3)
        rt = 1.0
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - 0.4 - rt)
        self.wait(5)
