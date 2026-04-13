from manim import *


class AreaModelMultiplicationScene(Scene):
    D = [6.27, 5.09, 5.76, 5.09, 5.35, 5.26, 4.92, 5.35, 5.64, 5.93]

    def construct(self):
        d = self.D
        title = Text("Area = multiplication!", font_size=40, color=PURPLE)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.52).to_edge(UP), run_time=0.55)
        eq = MathTex(r"3 \times 4", font_size=46, color=YELLOW).next_to(title, DOWN, buff=0.1)
        self.play(Write(eq), run_time=0.75)
        self.wait(d[1] - 0.55 - 0.75)

        unit_note = Text("Each tile = 1 unit square", font_size=28, color=GREEN).to_edge(DOWN)
        self.play(FadeIn(unit_note), run_time=0.55)
        self.wait(d[2] - 0.55)

        self.play(FadeOut(unit_note), run_time=0.35)
        frame_rect = Rectangle(width=2.35, height=1.78, color=YELLOW, stroke_width=4)
        frame_rect.shift(DOWN * 0.15)
        lbl_3 = Text("3 tall", font_size=26, color=ORANGE).next_to(frame_rect, LEFT, buff=0.2)
        lbl_4 = Text("4 wide", font_size=26, color=BLUE).next_to(frame_rect, DOWN, buff=0.2)
        self.play(Create(frame_rect), FadeIn(lbl_3), FadeIn(lbl_4), run_time=0.95)
        self.wait(d[3] - 0.95 - 0.35)

        fills = []
        pal = [RED, ORANGE, GOLD, GREEN, TEAL, BLUE, MAROON, PURPLE, PINK, RED_E, GREEN_E, YELLOW]
        for i in range(12):
            sq = Square(
                side_length=0.52,
                stroke_width=2,
                stroke_color=WHITE,
                fill_color=pal[i % len(pal)],
                fill_opacity=0.55,
            )
            fills.append(sq)
        grid = VGroup(*fills).arrange_in_grid(rows=3, cols=4, buff=0.06)
        grid.move_to(frame_rect.get_center())
        self.play(FadeIn(grid), run_time=1.15)
        self.wait(d[4] - 1.15)

        row0 = VGroup(*grid[:4])
        row1 = VGroup(*grid[4:8])
        row2 = VGroup(*grid[8:12])
        self.play(Indicate(row0, color=YELLOW, scale_factor=1.05), run_time=0.65)
        self.play(Indicate(row1, color=YELLOW, scale_factor=1.05), run_time=0.65)
        self.play(Indicate(row2, color=YELLOW, scale_factor=1.05), run_time=0.65)
        self.wait(d[5] - 0.65 * 3)

        full_box = SurroundingRectangle(grid, color=GOLD, buff=0.06)
        self.play(Create(full_box), run_time=0.55)
        self.wait(d[6] - 0.55)

        count_txt = Text("4 + 4 + 4 = 12 tiles", font_size=32, color=GOLD).to_edge(DOWN)
        self.play(Write(count_txt), run_time=0.85)
        self.wait(d[7] - 0.85)

        self.play(FadeOut(count_txt), run_time=0.35)
        area_txt = MathTex(r"\text{Area} = 12", font_size=40, color=GREEN).to_edge(DOWN)
        self.play(Write(area_txt), run_time=0.75)
        self.wait(d[8] - 0.75 - 0.35)

        fin = Text("See it, count it, multiply!", font_size=34, color=PURPLE).next_to(area_txt, UP, buff=0.35)
        self.play(FadeIn(fin), run_time=0.65)
        self.wait(d[9] - 0.65)

        self.play(
            FadeOut(fin),
            FadeOut(area_txt),
            FadeOut(full_box),
            FadeOut(grid),
            FadeOut(frame_rect),
            FadeOut(lbl_3),
            FadeOut(lbl_4),
            FadeOut(eq),
            FadeOut(title),
            run_time=0.5,
        )
        self.wait(0.5)
