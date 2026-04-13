from manim import *

class AbsoluteValueScene(Scene):
    D = [7.08, 4.92, 6.91, 7.13, 7.44, 6.98, 7.25, 7.37]

    def construct(self):
        d = self.D

        title = Text("Absolute Value", font_size=48, color=BLUE)
        sub = Text("Distance from zero", font_size=28, color=GREY_B).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(sub), run_time=3.0)
        self.wait(d[0] - 3.0)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.5)

        nline = NumberLine(x_range=[-6, 6, 1], length=11, include_numbers=True, font_size=22)
        zero_dot = Dot(nline.n2p(0), color=YELLOW, radius=0.1)
        self.play(Create(nline), FadeIn(zero_dot), run_time=2.0)

        # seg_01: "+5 is five steps right"
        pos5 = Dot(nline.n2p(5), color=GREEN, radius=0.08)
        brace_r = BraceBetweenPoints(nline.n2p(0), nline.n2p(5), UP, color=GREEN)
        brace_r_lab = Text("5 units", font_size=22, color=GREEN).next_to(brace_r, UP, buff=0.1)
        self.play(FadeIn(pos5), Create(brace_r), FadeIn(brace_r_lab), run_time=2.0)
        self.wait(d[1] - 2.0)

        # seg_02: "-5 is five steps left"
        neg5 = Dot(nline.n2p(-5), color=RED, radius=0.08)
        brace_l = BraceBetweenPoints(nline.n2p(-5), nline.n2p(0), UP, color=RED)
        brace_l_lab = Text("5 units", font_size=22, color=RED).next_to(brace_l, UP, buff=0.1)
        self.play(FadeIn(neg5), Create(brace_l), FadeIn(brace_l_lab), run_time=2.5)
        self.wait(d[2] - 2.5)
        self.wait(0.6)

        # seg_03: "|5| = 5, |-5| = 5"
        eq1 = MathTex(r"|5| = 5", font_size=36, color=GREEN).shift(DOWN * 1.5 + LEFT * 2.5)
        eq2 = MathTex(r"|-5| = 5", font_size=36, color=RED).shift(DOWN * 1.5 + RIGHT * 2.5)
        self.play(Write(eq1), Write(eq2), run_time=3.0)
        self.wait(d[3] - 3.0)

        # seg_04: "Vertical bars notation. |-3| = 3"
        self.play(FadeOut(brace_r), FadeOut(brace_r_lab), FadeOut(brace_l), FadeOut(brace_l_lab),
                  FadeOut(pos5), FadeOut(neg5), FadeOut(eq1), FadeOut(eq2), run_time=0.5)
        neg3 = Dot(nline.n2p(-3), color=ORANGE, radius=0.08)
        brace3 = BraceBetweenPoints(nline.n2p(-3), nline.n2p(0), UP, color=ORANGE)
        brace3_lab = Text("3", font_size=22, color=ORANGE).next_to(brace3, UP, buff=0.1)
        eq3 = MathTex(r"|-3| = 3", font_size=38, color=ORANGE).shift(DOWN * 1.5)
        self.play(FadeIn(neg3), Create(brace3), FadeIn(brace3_lab), Write(eq3), run_time=3.5)
        self.wait(d[4] - 4.0)

        # seg_05: "Distance is always positive."
        dist_note = Text("Distance is always non-negative", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(dist_note, shift=UP * 0.2), run_time=2.0)
        self.wait(d[5] - 2.0)
        self.wait(0.8)

        # seg_06: "|a - b| = distance between a and b"
        self.play(FadeOut(neg3), FadeOut(brace3), FadeOut(brace3_lab), FadeOut(eq3), FadeOut(dist_note), run_time=0.5)
        a_dot = Dot(nline.n2p(-2), color=BLUE, radius=0.08)
        b_dot = Dot(nline.n2p(3), color=RED, radius=0.08)
        a_lab = MathTex("a=-2", font_size=22, color=BLUE).next_to(a_dot, DOWN, buff=0.15)
        b_lab = MathTex("b=3", font_size=22, color=RED).next_to(b_dot, DOWN, buff=0.15)
        dist_brace = BraceBetweenPoints(nline.n2p(-2), nline.n2p(3), UP, color=YELLOW)
        dist_lab = MathTex("|a - b| = 5", font_size=22, color=YELLOW).next_to(dist_brace, UP, buff=0.1)
        self.play(FadeIn(a_dot), FadeIn(b_dot), FadeIn(a_lab), FadeIn(b_lab), run_time=2.0)
        self.play(Create(dist_brace), FadeIn(dist_lab), run_time=2.5)
        self.wait(d[6] - 4.5)

        # seg_07: "Simple but powerful."
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        takeaway = Text("Absolute value = distance from zero", font_size=32, color=BLUE)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.0)
        self.wait(d[7] - 2.6)
        self.play(FadeOut(takeaway), run_time=0.5)
