from manim import *


class MatrixTranspose280Scene(Scene):
    D = [3.89, 4.97, 5.33, 5.57, 5.11, 5.28, 4.83, 4.83, 4.92, 5.59]

    def construct(self):
        d = self.D
        t0 = Text("Matrix transpose", font_size=42, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.48).to_edge(UP), run_time=0.55)
        diag_txt = Text("Main diagonal", font_size=28, color=YELLOW)
        diag_txt.next_to(t0, DOWN, buff=0.3)
        self.play(FadeIn(diag_txt), run_time=0.55)
        self.wait(d[1] - 0.55 - 0.55)

        self.play(FadeOut(diag_txt), run_time=0.5)
        ij = Text("Entry (i, j) becomes (j, i)", font_size=28)
        ij.next_to(t0, DOWN, buff=0.35)
        self.play(Write(ij), run_time=0.6)
        self.wait(d[2] - 0.5 - 0.6)

        self.play(FadeOut(ij), run_time=0.5)
        mirror = Text("Reflect across the diagonal", font_size=28, color=GREEN)
        mirror.next_to(t0, DOWN, buff=0.35)
        self.play(FadeIn(mirror), run_time=0.55)
        self.wait(d[3] - 0.5 - 0.55)

        self.play(FadeOut(mirror), run_time=0.5)
        vals = [[1, 4], [2, 3]]
        cells = VGroup()
        for i in range(2):
            for j in range(2):
                cells.add(Text(str(vals[i][j]), font_size=44, color=WHITE))
        cells.arrange_in_grid(rows=2, cols=2, buff=0.85)
        cells.shift(LEFT * 0.2)
        bracket_l = Line(
            cells.get_corner(UL) + LEFT * 0.25 + UP * 0.15,
            cells.get_corner(DL) + LEFT * 0.25 + DOWN * 0.15,
            stroke_width=4,
        )
        bracket_r = Line(
            cells.get_corner(UR) + RIGHT * 0.25 + UP * 0.15,
            cells.get_corner(DR) + RIGHT * 0.25 + DOWN * 0.15,
            stroke_width=4,
        )
        dline = DashedLine(
            cells.get_corner(UL) + LEFT * 0.05 + UP * 0.12,
            cells.get_corner(DR) + RIGHT * 0.05 + DOWN * 0.12,
            color=YELLOW,
        )
        mat = VGroup(bracket_l, bracket_r, cells, dline)
        self.play(Create(bracket_l), Create(bracket_r), FadeIn(cells), run_time=0.65)
        self.play(Create(dline), run_time=0.55)
        self.wait(d[4] - 0.5 - 0.65 - 0.55)

        c0, c1, c2, c3 = cells[0], cells[1], cells[2], cells[3]
        p01, p10 = c1.get_center(), c2.get_center()
        self.play(c1.animate.move_to(p10), c2.animate.move_to(p01), run_time=0.85)
        self.wait(d[5] - 0.85)

        self.play(Indicate(VGroup(c0, c3), color=TEAL), run_time=0.55)
        self.wait(d[6] - 0.55)

        self.play(FadeOut(mat), run_time=0.5)
        at = MathTex(r"A^{\mathsf{T}}", font_size=48, color=ORANGE)
        at.next_to(t0, DOWN, buff=0.55)
        self.play(Write(at), run_time=0.6)
        self.wait(d[7] - 0.5 - 0.6)

        self.play(FadeOut(at), run_time=0.5)
        big = Text("Same idea for any square size", font_size=28)
        big.next_to(t0, DOWN, buff=0.4)
        self.play(FadeIn(big), run_time=0.55)
        self.wait(d[8] - 0.5 - 0.55)

        self.play(FadeOut(big), run_time=0.5)
        fin = Text("Transpose = reflection across the diagonal", font_size=26, color=GOLD)
        fin.next_to(t0, DOWN, buff=0.4)
        self.play(Write(fin), run_time=0.6)
        self.wait(d[9] - 0.5 - 0.6)

        self.play(FadeOut(fin), FadeOut(t0), run_time=0.5)
        self.wait(0.5)
