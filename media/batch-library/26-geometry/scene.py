from manim import *
import numpy as np


class GenScene26(Scene):
    def construct(self):
        D = [7.03, 6.48, 8.04, 5.66, 6.33, 8.06, 7.51, 5.44] * 8
        i = 0
        title = Text("Pythagorean Theorem: Squares on Sides", font_size=28, color=GOLD).to_edge(UP)
        rt = 1.0
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        s = 0.42
        A = np.array([-1.2, -0.85, 0.0])
        B = np.array([0.45, -0.85, 0.0])
        C = np.array([-1.2, 0.4, 0.0])
        tri = VGroup(Line(A, B), Line(B, C), Line(C, A)).set_stroke(WHITE, 3)
        la = MathTex("a=3", font_size=24, color=GREEN).next_to(Line(A, B), DOWN, buff=0.12)
        lb = MathTex("b=4", font_size=24, color=GREEN).next_to(Line(A, C), LEFT, buff=0.12)
        lc = MathTex("c=5", font_size=24, color=BLUE).next_to(Line(B, C), UR, buff=0.08)
        cap = Text("Right triangle with legs 3 and 4, hypotenuse 5", font_size=22).shift(DOWN * 1.95)
        main = VGroup(tri, la, lb, lc, cap)
        rt = 1.6
        self.play(Create(tri), Write(la), Write(lb), Write(lc), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        sq_a = Square(side_length=3 * s, color=GREEN, stroke_width=2).move_to(A + DOWN * 1.5 * s + RIGHT * 1.5 * s)
        sq_b = Square(side_length=4 * s, color=TEAL, stroke_width=2).move_to(C + LEFT * 2 * s + UP * 2 * s)
        sq_c = Square(side_length=5 * s, color=BLUE, stroke_width=2).move_to((B + C) / 2 + UR * 1.2 * s)
        tri = VGroup(Line(A, B), Line(B, C), Line(C, A)).set_stroke(WHITE, 3)
        ta = MathTex("a^2=9", font_size=26, color=GREEN).next_to(sq_a, DOWN, buff=0.15)
        tb = MathTex("b^2=16", font_size=26, color=TEAL).next_to(sq_b, LEFT, buff=0.15)
        tc = MathTex("c^2=25", font_size=26, color=BLUE).next_to(sq_c, UR, buff=0.12)
        cap = Text("Square built on each side", font_size=22).shift(DOWN * 1.95)
        main = VGroup(tri, sq_a, sq_b, sq_c, ta, tb, tc, cap)
        rt = 1.65
        self.play(Create(tri), DrawBorderThenFill(sq_a), DrawBorderThenFill(sq_b), DrawBorderThenFill(sq_c), Write(ta), Write(tb), Write(tc), FadeIn(cap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        f = MathTex(r"a^2+b^2=c^2", font_size=34).shift(UP * 0.35)
        cap = Text("Target identity for any right triangle", font_size=22).shift(DOWN * 1.95)
        main = VGroup(f, cap)
        rt = 1.25
        self.play(Write(f), FadeIn(cap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        chk = MathTex(r"9+16=25", font_size=32).shift(UP * 0.2)
        main = VGroup(chk)
        rt = 1.1
        self.play(Write(chk), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        pic = Text("Rearrangement proof: four copies of the triangle\nfill a c-square leaving a hole of area (b−a)²", font_size=22).shift(UP * 0.05)
        main = VGroup(pic)
        rt = 1.15
        self.play(FadeIn(pic), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        pic2 = Text("Algebra matches counting squares; 3-4-5 is the smallest integer triple", font_size=22).shift(UP * 0.05)
        main = VGroup(pic2)
        rt = 1.1
        self.play(FadeIn(pic2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.5
        self.play(FadeOut(VGroup(title, main)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text("On a right triangle, squares on legs sum to the square on the hypotenuse:\na² + b² = c² (here 9 + 16 = 25).", font_size=22).next_to(kt, DOWN, buff=0.28)
        rt = 1.05
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
