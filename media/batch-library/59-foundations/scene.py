from manim import *


class PascalsTriangleScene(Scene):
    D = [5.77, 4.42, 4.27, 5.25, 5.85, 5.02, 5.02, 4.05, 5.02, 6.45]

    def cell(self, row, k, h=0.72, v=0.52):
        x = (k - row / 2) * h
        y = 2.1 - row * v
        return np.array([x, y, 0])

    def construct(self):
        d = self.D
        title = Text("Pascal's Triangle", font_size=40, color=BLUE)
        self.play(Write(title), run_time=2.0)
        self.wait(d[0] - 2.0)

        self.play(FadeOut(title), run_time=0.5)
        n0 = Text("1", font_size=36, color=WHITE).move_to(self.cell(0, 0))
        self.play(FadeIn(n0, shift=DOWN), run_time=1.2)
        self.wait(d[1] - 0.5 - 1.2)

        a10 = Text("1", font_size=36).move_to(self.cell(1, 0))
        a11 = Text("1", font_size=36).move_to(self.cell(1, 1))
        self.play(FadeIn(a10, shift=UP), FadeIn(a11, shift=UP), run_time=1.3)
        self.wait(d[2] - 1.3)

        r2 = VGroup(
            Text("1", font_size=36).move_to(self.cell(2, 0)),
            Text("2", font_size=36, color=YELLOW).move_to(self.cell(2, 1)),
            Text("1", font_size=36).move_to(self.cell(2, 2)),
        )
        p0 = Dot(self.cell(1, 0), radius=0.06, color=ORANGE)
        p1 = Dot(self.cell(1, 1), radius=0.06, color=ORANGE)
        self.play(FadeIn(r2[0]), FadeIn(r2[2]), run_time=0.9)
        self.play(Create(p0), Create(p1), Indicate(r2[1], color=YELLOW), run_time=1.4)
        self.wait(d[3] - 0.9 - 1.4)

        line_l = Line(self.cell(1, 0), self.cell(2, 1), color=ORANGE, stroke_width=2)
        line_r = Line(self.cell(1, 1), self.cell(2, 1), color=ORANGE, stroke_width=2)
        self.play(Create(line_l), Create(line_r), run_time=1.2)
        self.wait(d[4] - 1.2)

        rule = Text("interior = left parent + right parent", font_size=26, color=GREEN).to_edge(DOWN)
        self.play(Write(rule), run_time=1.5)
        self.wait(d[5] - 1.5)

        eq = Text("1 + 2 = 3", font_size=40).next_to(r2[1], DOWN, buff=0.55)
        self.play(Write(eq), run_time=1.4)
        self.wait(d[6] - 1.4)

        self.play(
            FadeOut(eq),
            FadeOut(rule),
            FadeOut(line_l),
            FadeOut(line_r),
            FadeOut(p0),
            FadeOut(p1),
            run_time=0.45,
        )
        r3 = VGroup(
            Text("1", font_size=34).move_to(self.cell(3, 0)),
            Text("3", font_size=34, color=TEAL).move_to(self.cell(3, 1)),
            Text("3", font_size=34, color=TEAL).move_to(self.cell(3, 2)),
            Text("1", font_size=34).move_to(self.cell(3, 3)),
        )
        self.play(LaggedStart(*[FadeIn(t, shift=UP) for t in r3], lag_ratio=0.2), run_time=1.5)
        self.wait(d[7] - 1.5)

        r4_mid = Text("6", font_size=34, color=MAROON).move_to(self.cell(4, 2))
        r4_rest = VGroup(
            Text("1", font_size=32).move_to(self.cell(4, 0)),
            Text("4", font_size=32).move_to(self.cell(4, 1)),
            Text("4", font_size=32).move_to(self.cell(4, 3)),
            Text("1", font_size=32).move_to(self.cell(4, 4)),
        )
        self.play(FadeIn(r4_rest, shift=DOWN), run_time=1.2)
        self.play(FadeIn(r4_mid, scale=0.5), run_time=1.0)
        self.wait(d[8] - 1.2 - 1.0)

        recap = Text("each entry sums its two parents above", font_size=30, color=BLUE_B).to_edge(DOWN)
        tri = VGroup(n0, a10, a11, r2, r3, r4_rest, r4_mid)
        box = SurroundingRectangle(tri, color=BLUE, buff=0.15)
        self.play(Create(box), Write(recap), run_time=1.8)
        self.wait(max(0.1, d[9] - 1.8 - 0.5 - 0.5))
        self.play(FadeOut(VGroup(tri, box, recap)), run_time=0.5)
        self.wait(0.5)
