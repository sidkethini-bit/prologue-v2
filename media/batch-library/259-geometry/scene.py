from manim import *
import numpy as np


class GenScene259(Scene):
    def construct(self):
        D = [7.77, 7.75, 6.79, 6.72, 6.6, 7.15, 6.67, 8.37] * 8
        i = 0
        title = Text("Angle Bisector Theorem", font_size=28, color=GOLD).to_edge(UP)
        rt = 1.0
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        A = np.array([0.0, 1.05, 0.0])
        B = np.array([-2.5, -1.0, 0.0])
        C = np.array([2.5, -1.0, 0.0])
        Dp = B + (3.0 / 5.0) * (C - B)
        tri = VGroup(Line(A, B), Line(B, C), Line(C, A)).set_stroke(WHITE, 3)
        la = MathTex("A", font_size=26).next_to(A, UP, buff=0.08)
        lb = MathTex("B", font_size=26).next_to(B, DL, buff=0.08)
        lc = MathTex("C", font_size=26).next_to(C, DR, buff=0.08)
        cap = Text("Triangle ABC", font_size=22).shift(DOWN * 1.95)
        main = VGroup(tri, la, lb, lc, cap)
        rt = 1.5
        self.play(Create(tri), Write(la), Write(lb), Write(lc), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        tri = VGroup(Line(A, B), Line(B, C), Line(C, A)).set_stroke(WHITE, 3)
        bis = Line(A, Dp, color=YELLOW, stroke_width=3)
        ld = MathTex("D", font_size=26).next_to(Dp, DOWN, buff=0.1)
        cap = Text("Bisect angle A; D lies on BC", font_size=22).shift(DOWN * 1.95)
        main = VGroup(tri, la, lb, lc, bis, ld, cap)
        rt = 1.55
        self.play(Create(tri), Write(la), Write(lb), Write(lc), Create(bis), Write(ld), FadeIn(cap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        f = MathTex(r"\frac{BD}{DC}=\frac{AB}{AC}", font_size=32).shift(UP * 0.35)
        cap = Text("Angle bisector theorem", font_size=22).shift(DOWN * 1.95)
        main = VGroup(f, cap)
        rt = 1.35
        self.play(Write(f), FadeIn(cap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        ex = MathTex(r"AB=6,\ AC=4,\ BD=3,\ DC=2", font_size=26).shift(UP * 0.45)
        chk = MathTex(r"\frac{3}{2}=\frac{6}{4}", font_size=30).shift(DOWN * 0.35)
        main = VGroup(ex, chk)
        rt = 1.35
        self.play(Write(ex), Write(chk), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        t = Text("The bisector splits BC in the same ratio as the adjacent sides", font_size=22).shift(UP * 0.25)
        main = VGroup(t)
        rt = 1.05
        self.play(FadeIn(t), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        t2 = Text("Classic proofs use equal heights or the law of sines in triangles ABD and ACD", font_size=22).shift(UP * 0.35)
        t3 = Text("Mass points and Stewart’s theorem often appear in related exercises", font_size=22).next_to(t2, DOWN, buff=0.28)
        main = VGroup(t2, t3)
        rt = 1.2
        self.play(FadeIn(t2), FadeIn(t3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.5
        self.play(FadeOut(VGroup(title, main)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text("Internal bisector from A hits BC at D with BD/DC = AB/AC.", font_size=22).next_to(kt, DOWN, buff=0.4)
        rt = 1.0
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
