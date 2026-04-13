from manim import *


class MatrixInverse281Scene(Scene):
    D = [4.83, 4.56, 5.67, 4.95, 4.85, 4.87, 5.21, 4.87, 5.28, 4.51]

    def aug_row(self, row_vals, pivot_j=None):
        texts = VGroup(*[Text(str(v), font_size=34) for v in row_vals])
        texts.arrange(RIGHT, buff=0.45)
        if pivot_j is not None:
            box = SurroundingRectangle(texts[pivot_j], color=RED, buff=0.12)
            return VGroup(texts, box)
        return texts

    def construct(self):
        d = self.D
        t0 = Text("Inverse via row reduction", font_size=40, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.5).to_edge(UP), run_time=0.55)
        bar = MathTex(r"\mid", font_size=48).shift(UP * 0.15)
        left = Text("A", font_size=32).next_to(bar, LEFT, buff=0.9).shift(UP * 0.35)
        right = Text("I", font_size=32).next_to(bar, RIGHT, buff=0.9).shift(UP * 0.35)
        self.play(FadeIn(left), FadeIn(bar), FadeIn(right), run_time=0.65)
        self.wait(d[1] - 0.55 - 0.65)

        self.play(FadeOut(left), FadeOut(bar), FadeOut(right), run_time=0.5)
        ops = Text("Swap, scale, add multiples of rows", font_size=26)
        ops.next_to(t0, DOWN, buff=0.35)
        self.play(Write(ops), run_time=0.65)
        self.wait(d[2] - 0.5 - 0.65)

        self.play(FadeOut(ops), run_time=0.5)
        goal = Text("Reduce the left block to identity", font_size=28, color=GREEN)
        goal.next_to(t0, DOWN, buff=0.35)
        self.play(FadeIn(goal), run_time=0.55)
        self.wait(d[3] - 0.5 - 0.55)

        self.play(FadeOut(goal), run_time=0.5)
        div = DashedLine(LEFT * 0.35 + UP * 0.35, LEFT * 0.35 + DOWN * 0.85, color=GRAY)
        r1 = self.aug_row([2, 1, 1, 0], pivot_j=0)
        r2 = self.aug_row([1, 1, 0, 1], pivot_j=0)
        r1.shift(UP * 0.35)
        r2.shift(DOWN * 0.45)
        self.play(FadeIn(r1), FadeIn(r2), Create(div), run_time=0.7)
        self.wait(d[4] - 0.5 - 0.7)

        r1b = self.aug_row([1, 1, 0, 1], pivot_j=0)
        r2b = self.aug_row([2, 1, 1, 0], pivot_j=2)
        r1b.move_to(r1, aligned_edge=LEFT)
        r2b.move_to(r2, aligned_edge=LEFT)
        self.play(ReplacementTransform(r1, r1b), ReplacementTransform(r2, r2b), run_time=0.85)
        self.wait(d[5] - 0.85)

        r1c = self.aug_row([1, 1, 0, 1], pivot_j=0)
        r2c = self.aug_row([0, -1, 1, -2], pivot_j=1)
        r1c.move_to(r1b, aligned_edge=LEFT)
        r2c.move_to(r2b, aligned_edge=LEFT)
        self.play(ReplacementTransform(r1b, r1c), ReplacementTransform(r2b, r2c), run_time=0.85)
        self.wait(d[6] - 0.85)

        r1d = self.aug_row([1, 1, 0, 1], pivot_j=0)
        r2d = self.aug_row([0, 1, -1, 2], pivot_j=1)
        r1d.move_to(r1c, aligned_edge=LEFT)
        r2d.move_to(r2c, aligned_edge=LEFT)
        self.play(ReplacementTransform(r1c, r1d), ReplacementTransform(r2c, r2d), run_time=0.85)
        self.wait(d[7] - 0.85)

        r1e = self.aug_row([1, 0, 1, -1], pivot_j=0)
        r2e = self.aug_row([0, 1, -1, 2], pivot_j=1)
        r1e.move_to(r1d, aligned_edge=LEFT)
        r2e.move_to(r2d, aligned_edge=LEFT)
        self.play(ReplacementTransform(r1d, r1e), ReplacementTransform(r2d, r2e), run_time=0.85)
        self.wait(d[8] - 0.85)

        lab = Text("Inverse on the right", font_size=26, color=YELLOW).next_to(t0, DOWN, buff=0.4)
        inv = IntegerMatrix([[1, -1], [-1, 2]], v_buff=0.55, h_buff=0.55)
        inv.next_to(lab, DOWN, buff=0.45)
        self.play(FadeIn(lab), FadeIn(inv), run_time=0.65)
        self.wait(d[9] - 0.65)

        self.play(
            FadeOut(inv), FadeOut(lab), FadeOut(r1e), FadeOut(r2e), FadeOut(div), FadeOut(t0),
            run_time=0.5,
        )
        self.wait(0.5)
