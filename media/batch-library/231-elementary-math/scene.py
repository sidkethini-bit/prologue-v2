from manim import *


class RectangleAreaScene(Scene):
    D = [6.25, 5.77, 6.81, 6.41, 6.81, 5.93, 6.25, 6.09, 6.33, 6.39]

    def construct(self):
        d = self.D
        title = Text("Area with unit squares", font_size=40, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.25)
        self.wait(d[0] - 1.25)

        tile = Text("Each little square is one unit tile", font_size=30, color=YELLOW)
        tile.next_to(title, DOWN, buff=0.15)
        self.play(FadeIn(tile), run_time=0.75)
        self.wait(d[1] - 0.75)

        cols, rows = 3, 2
        cell = 0.55
        origin = LEFT * 1.35 + UP * 0.15
        grid = VGroup()
        for r in range(rows):
            for c in range(cols):
                sq = Square(side_length=cell, color=GREEN, fill_opacity=0.55, stroke_width=2)
                sq.move_to(origin + RIGHT * (c * cell) + DOWN * (r * cell))
                grid.add(sq)
        border = SurroundingRectangle(grid, color=WHITE, buff=0, stroke_width=4)
        self.play(Create(border), *[GrowFromCenter(s) for s in grid], run_time=1.75)
        self.wait(d[2] - 1.75)

        count = Text("Six tiles fit inside", font_size=34, color=GREEN)
        count.next_to(border, DOWN, buff=0.35)
        self.play(Write(count), run_time=1.0)
        self.wait(d[3] - 1.0)

        mult = MathTex(r"3 \times 2 = 6", font_size=44, color=YELLOW)
        mult.next_to(count, DOWN, buff=0.25)
        self.play(Write(mult), run_time=1.25)
        self.wait(d[4] - 1.25)

        row_note = Text("Each full row has the same number of tiles", font_size=28, color=GRAY)
        row_note.to_edge(RIGHT, buff=0.2).shift(UP * 0.6)
        self.play(FadeIn(row_note), Indicate(grid[0:3], scale_factor=1.05), run_time=1.0)
        self.wait(d[5] - 1.0)

        wide = VGroup()
        for c in range(4):
            sq = Square(side_length=cell * 0.85, color=TEAL, fill_opacity=0.45, stroke_width=2)
            sq.move_to(origin + RIGHT * ((cols + 0.5 + c) * cell) + DOWN * 0.2)
            wide.add(sq)
        self.play(*[GrowFromCenter(s) for s in wide], run_time=1.25)
        self.wait(d[6] - 1.25)

        sq_unit = Text("Area uses square units", font_size=30, color=BLUE)
        sq_unit.next_to(row_note, DOWN, buff=0.2, aligned_edge=LEFT)
        self.play(FadeIn(sq_unit), run_time=0.75)
        self.wait(d[7] - 0.75)

        compare = Text("Perimeter walks the edge; area covers the inside", font_size=26, color=ORANGE)
        compare.to_edge(DOWN, buff=0.35)
        self.play(FadeIn(compare), run_time=0.75)
        self.wait(d[8] - 0.75)

        self.play(Indicate(VGroup(grid, border), scale_factor=1.03), run_time=1.0)
        self.wait(d[9] - 1.5)
        self.play(
            FadeOut(title),
            FadeOut(tile),
            FadeOut(border),
            FadeOut(grid),
            FadeOut(wide),
            FadeOut(count),
            FadeOut(mult),
            FadeOut(row_note),
            FadeOut(sq_unit),
            FadeOut(compare),
            run_time=0.5,
        )
        self.wait(0.5)
