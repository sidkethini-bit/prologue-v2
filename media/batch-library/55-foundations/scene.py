from manim import *


class SigmaNotationScene(Scene):
    D = [5.0, 5.0, 5.15, 4.78, 4.03, 6.05, 4.1, 4.62, 4.25, 4.85]

    def construct(self):
        d = self.D

        # seg 0
        title = Text("Sigma notation", font_size=46, color=BLUE)
        title.to_edge(UP, buff=0.45)
        sub = Text("Compact symbol for a sum", font_size=30, color=WHITE)
        sub.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=1.3)
        self.play(FadeIn(sub), run_time=1.1)
        self.wait(d[0] - 2.4)
        self.play(FadeOut(sub), run_time=0.4)

        # seg 1 — sigma + limits only
        sig = MathTex(r"\sum", font_size=72, color=YELLOW)
        sig.move_to(LEFT * 0.3 + UP * 0.1)
        low = MathTex(r"k=1", font_size=34, color=WHITE)
        low.next_to(sig, DOWN, buff=0.38)
        hi = MathTex(r"4", font_size=34, color=WHITE)
        hi.next_to(sig, UP, buff=0.38)
        self.play(Write(sig), run_time=1.2)
        self.play(Write(low), Write(hi), run_time=1.4)
        self.wait(d[1] - 2.6)

        # seg 2 — summand k
        expr = MathTex(r"k", font_size=48, color=GREEN).next_to(sig, RIGHT, buff=0.4)
        self.play(Write(expr), run_time=1.1)
        self.wait(d[2] - 1.1)

        # seg 3
        expand = MathTex(r"1 + 2 + 3 + 4", font_size=40, color=WHITE)
        expand.move_to(DOWN * 1.35)
        self.play(Write(expand), run_time=1.5)
        self.wait(d[3] - 1.5)

        # seg 4
        eq = MathTex(r"= 10", font_size=44, color=GOLD).next_to(expand, RIGHT, buff=0.35)
        self.play(Write(eq), run_time=0.95)
        self.wait(d[4] - 0.95)
        whole = VGroup(sig, low, hi, expr)
        self.play(
            FadeOut(title),
            FadeOut(whole),
            FadeOut(expand),
            FadeOut(eq),
            run_time=0.5,
        )

        # seg 5
        ax = NumberLine(
            x_range=[0, 5, 1],
            length=6,
            include_numbers=True,
            font_size=22,
        ).shift(DOWN * 0.5)
        seg_line = Line(ax.number_to_point(1), ax.number_to_point(4), color=BLUE)
        b1 = Brace(seg_line, direction=UP, color=BLUE)
        b_low = Text("start at one, stop at four", font_size=26, color=BLUE)
        b_low.next_to(b1, UP, buff=0.12)
        self.play(Create(ax), run_time=1.1)
        self.play(Create(seg_line), Create(b1), Write(b_low), run_time=1.55)
        self.wait(d[5] - 2.65)
        self.play(FadeOut(ax), FadeOut(seg_line), FadeOut(b1), FadeOut(b_low), run_time=0.45)

        # seg 6
        inner = MathTex(r"\sum_{k=1}^{4} k^2", font_size=44, color=PURPLE)
        inner.move_to(UP * 0.2)
        note = Text("The expression inside can change", font_size=28, color=GREY_A)
        note.to_edge(DOWN, buff=0.55)
        self.play(Write(inner), run_time=1.45)
        self.play(FadeIn(note), run_time=1.0)
        self.wait(d[6] - 2.45)
        self.play(FadeOut(inner), FadeOut(note), run_time=0.4)

        # seg 7
        left = MathTex(r"\sum_{k=1}^{n} a_k", font_size=36, color=YELLOW)
        mid = Text("means", font_size=28, color=WHITE)
        right = MathTex(r"a_1 + a_2 + \cdots + a_n", font_size=32, color=GREEN)
        row = VGroup(left, mid, right).arrange(RIGHT, buff=0.25)
        row.move_to(ORIGIN)
        self.play(Write(left), run_time=1.0)
        self.play(Write(mid), run_time=0.7)
        self.play(Write(right), run_time=1.4)
        self.wait(d[7] - 3.1)
        self.play(FadeOut(row), run_time=0.45)

        # seg 8
        chk = Text("Read bottom and top indices before expanding", font_size=28, color=ORANGE)
        chk.move_to(ORIGIN)
        self.play(Write(chk), run_time=1.45)
        self.wait(d[8] - 1.45)
        self.play(FadeOut(chk), run_time=0.45)

        # seg 9
        pr = Text("Start with short sums to build confidence", font_size=32, color=TEAL)
        pr.move_to(ORIGIN)
        self.play(Write(pr), run_time=1.55)
        self.wait(d[9] - 1.55)
        self.play(FadeOut(pr), run_time=0.45)

        self.wait(0.5)
