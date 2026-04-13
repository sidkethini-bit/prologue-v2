from manim import *


class RowReduce485Scene(Scene):
    D = [4.9, 5.35, 4.56, 4.83, 4.15, 5.33, 3.99, 4.9, 5.35, 4.56]

    def row_group(self, nums, pivots):
        cells = VGroup(*[Text(str(n), font_size=30) for n in nums])
        cells.arrange(RIGHT, buff=0.38)
        boxes = VGroup()
        for j in pivots:
            boxes.add(SurroundingRectangle(cells[j], color=RED, buff=0.1))
        return VGroup(cells, boxes)

    def construct(self):
        d = self.D
        t0 = Text("Row reduction with pivots", font_size=38, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.5).to_edge(UP), run_time=0.55)
        r1 = Text("Elementary row operations only", font_size=28).next_to(t0, DOWN, buff=0.35)
        self.play(FadeIn(r1), run_time=0.55)
        self.wait(d[1] - 0.55 - 0.55)

        self.play(FadeOut(r1), run_time=0.5)
        r2 = Text("Each pivot column gets a leading one", font_size=26)
        r2.next_to(t0, DOWN, buff=0.35)
        self.play(Write(r2), run_time=0.6)
        self.wait(d[2] - 0.5 - 0.6)

        self.play(FadeOut(r2), run_time=0.5)
        r3 = Text("Red boxes mark pivot positions", font_size=28, color=YELLOW)
        r3.next_to(t0, DOWN, buff=0.35)
        self.play(FadeIn(r3), run_time=0.55)
        self.wait(d[3] - 0.5 - 0.55)

        self.play(FadeOut(r3), run_time=0.5)
        bar = MathTex(r"\mid", font_size=40).shift(LEFT * 0.15)
        g1 = self.row_group([0, 2, 1, 4], [1])
        g2 = self.row_group([1, 1, 2, 3], [0])
        g3 = self.row_group([2, 0, 1, 1], [0])
        rows = VGroup(g1, g2, g3).arrange(DOWN, buff=0.55).shift(DOWN * 0.15)
        aug = VGroup(rows, bar)
        self.play(FadeIn(rows), FadeIn(bar), run_time=0.75)
        self.wait(d[4] - 0.5 - 0.75)

        h1 = self.row_group([1, 1, 2, 3], [0])
        h2 = self.row_group([0, 2, 1, 4], [1])
        h3 = self.row_group([2, 0, 1, 1], [0])
        rows2 = VGroup(h1, h2, h3).arrange(DOWN, buff=0.55).shift(DOWN * 0.15)
        self.play(ReplacementTransform(rows, rows2), run_time=0.85)
        self.wait(d[5] - 0.85)

        k1 = self.row_group([1, 1, 2, 3], [0])
        k2 = self.row_group([0, 1, -3, -2], [1])
        k3 = self.row_group([0, -2, -3, -5], [1])
        rows3 = VGroup(k1, k2, k3).arrange(DOWN, buff=0.55).shift(DOWN * 0.15)
        self.play(ReplacementTransform(rows2, rows3), run_time=0.85)
        self.wait(d[6] - 0.85)

        s1 = self.row_group([1, 1, 2, 3], [0])
        s2 = self.row_group([0, 1, -3, -2], [1])
        s3 = self.row_group([0, 1, 1.5, 2.5], [1])
        rows4 = VGroup(s1, s2, s3).arrange(DOWN, buff=0.55).shift(DOWN * 0.15)
        self.play(ReplacementTransform(rows3, rows4), run_time=0.85)
        self.wait(d[7] - 0.85)

        f1 = self.row_group([1, 0, 5, 5.5], [0, 2])
        f2 = self.row_group([0, 1, -3, -2], [1, 2])
        f3 = self.row_group([0, 0, 4.5, 4.5], [2])
        rows5 = VGroup(f1, f2, f3).arrange(DOWN, buff=0.55).shift(DOWN * 0.15)
        self.play(ReplacementTransform(rows4, rows5), run_time=0.85)
        self.wait(d[8] - 0.85)

        self.play(FadeOut(rows5), FadeOut(bar), run_time=0.5)
        fin = Text("Pivot columns show rank structure", font_size=28, color=GOLD)
        fin.next_to(t0, DOWN, buff=0.4)
        self.play(Write(fin), run_time=0.55)
        self.wait(d[9] - 0.5 - 0.55)

        self.play(FadeOut(fin), FadeOut(t0), run_time=0.5)
        self.wait(0.5)
