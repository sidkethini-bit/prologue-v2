from manim import *


class SymmetryFoldScene(Scene):
    D = [6.09, 6.25, 6.41, 6.89, 6.41, 6.65, 6.49, 6.57, 5.93, 6.23]

    def construct(self):
        d = self.D
        title = Text("Symmetry", font_size=44, color=PURPLE)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.25)
        self.wait(d[0] - 1.25)

        axis_txt = Text("Line of symmetry", font_size=34, color=YELLOW)
        axis_txt.next_to(title, DOWN, buff=0.2)
        self.play(FadeIn(axis_txt), run_time=0.75)
        self.wait(d[1] - 0.75)

        heart = Text("\u2665", font_size=90, color=PINK)
        heart.shift(LEFT * 2.5 + DOWN * 0.15)
        fold = DashedLine(heart.get_top() + UP * 0.05, heart.get_bottom() + DOWN * 0.05, color=YELLOW, stroke_width=3)
        self.play(Write(heart), Create(fold), run_time=1.5)
        self.wait(d[2] - 1.5)

        sq = Square(side_length=1.8, color=BLUE, fill_opacity=0.35, stroke_width=3)
        sq.shift(RIGHT * 1.8 + DOWN * 0.1)
        vline = DashedLine(sq.get_top(), sq.get_bottom(), color=YELLOW, stroke_width=3)
        self.play(Create(sq), Create(vline), run_time=1.25)
        self.wait(d[3] - 1.25)

        diag = DashedLine(sq.get_corner(UL), sq.get_corner(DR), color=GREEN, stroke_width=3)
        self.play(Create(diag), run_time=0.75)
        self.wait(d[4] - 0.75)

        rect = Rectangle(width=2.4, height=1.4, color=TEAL, fill_opacity=0.3, stroke_width=3)
        rect.shift(DOWN * 1.85)
        rv = DashedLine(rect.get_top(), rect.get_bottom(), color=YELLOW, stroke_width=3)
        rh = DashedLine(rect.get_left(), rect.get_right(), color=ORANGE, stroke_width=3)
        self.play(Create(rect), Create(rv), Create(rh), run_time=1.5)
        self.wait(d[5] - 1.5)

        match = Text("Halves match on a true fold line", font_size=28, color=GREEN)
        match.to_edge(RIGHT, buff=0.25).shift(UP * 1.0)
        self.play(FadeIn(match), run_time=0.75)
        self.wait(d[6] - 0.75)

        bad = DashedLine(rect.get_corner(UL) + RIGHT * 0.2, rect.get_corner(DR) + LEFT * 0.2, color=RED, stroke_width=2)
        cross = Text("Not every slanted line works", font_size=26, color=RED)
        cross.next_to(match, DOWN, buff=0.15, aligned_edge=LEFT)
        self.play(Create(bad), FadeIn(cross), run_time=1.0)
        self.wait(d[7] - 1.0)

        self.play(Indicate(VGroup(sq, rect, heart), scale_factor=1.03), run_time=1.0)
        self.wait(d[8] - 1.0)

        self.play(Indicate(fold, scale_factor=1.08), run_time=1.0)
        self.wait(d[9] - 1.5)
        self.play(
            FadeOut(title),
            FadeOut(axis_txt),
            FadeOut(heart),
            FadeOut(fold),
            FadeOut(sq),
            FadeOut(vline),
            FadeOut(diag),
            FadeOut(rect),
            FadeOut(rv),
            FadeOut(rh),
            FadeOut(match),
            FadeOut(bad),
            FadeOut(cross),
            run_time=0.5,
        )
        self.wait(0.5)
