from manim import *


class PlaceValueBundledScene(Scene):
    D = [5.52, 6.31, 6.15, 6.03, 5.5, 6.58, 4.54, 4.27, 4.54, 5.02]

    def construct(self):
        d = self.D

        title = Text("Place value", font_size=42, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.2)
        self.wait(d[0] - 1.2)

        sub = Text("Hundreds, tens, and ones", font_size=32, color=TEAL)
        sub.next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(sub), run_time=1.0)
        self.wait(d[1] - 1.0)

        h_title = Text("Hundreds", font_size=28, color=PURPLE).move_to(LEFT * 4 + UP * 2)
        flat_demo = Square(side_length=1.0, color=PURPLE, fill_opacity=0.5, stroke_width=3)
        flat_demo.next_to(h_title, DOWN, buff=0.4)
        h_note = Text("1 flat = 100", font_size=24, color=GRAY_A).next_to(flat_demo, DOWN, buff=0.2)
        self.play(Write(h_title), GrowFromCenter(flat_demo), FadeIn(h_note), run_time=1.5)
        self.wait(d[2] - 1.5)

        t_title = Text("Tens", font_size=28, color=ORANGE).move_to(UP * 2)
        rod = Rectangle(width=0.35, height=1.6, color=ORANGE, fill_opacity=0.55, stroke_width=3)
        rod.next_to(t_title, DOWN, buff=0.4)
        t_note = Text("1 rod = 10", font_size=24, color=GRAY_A).next_to(rod, DOWN, buff=0.2)
        self.play(Write(t_title), GrowFromCenter(rod), FadeIn(t_note), run_time=1.5)
        self.wait(d[3] - 1.5)

        o_title = Text("Ones", font_size=28, color=GREEN).move_to(RIGHT * 4 + UP * 2)
        cube = Square(side_length=0.32, color=GREEN, fill_opacity=0.7, stroke_width=3)
        cube.next_to(o_title, DOWN, buff=0.45)
        o_note = Text("1 cube = 1", font_size=24, color=GRAY_A).next_to(cube, DOWN, buff=0.2)
        self.play(Write(o_title), GrowFromCenter(cube), FadeIn(o_note), run_time=1.5)
        self.wait(d[4] - 1.5)

        self.play(
            FadeOut(VGroup(h_title, flat_demo, h_note, t_title, rod, t_note, o_title, cube, o_note)),
            run_time=0.5,
        )
        big = MathTex("352", font_size=72, color=YELLOW).move_to(UP * 0.3)
        self.play(Write(big), run_time=1.5)
        self.wait(d[5] - 2.0)

        col_h = Text("100s", font_size=26, color=PURPLE).move_to(LEFT * 3.5 + DOWN * 0.8)
        flats = VGroup(
            *[
                Square(side_length=0.55, color=PURPLE, fill_opacity=0.55, stroke_width=2).shift(LEFT * 3.5 + DOWN * 1.8 + RIGHT * i * 0.62)
                for i in range(3)
            ]
        )
        self.play(FadeIn(col_h), *[GrowFromCenter(f) for f in flats], run_time=1.5)
        self.wait(d[6] - 1.5)

        col_t = Text("10s", font_size=26, color=ORANGE).move_to(DOWN * 0.8)
        rods = VGroup(
            *[
                Rectangle(width=0.22, height=0.9, color=ORANGE, fill_opacity=0.55, stroke_width=2).shift(
                    DOWN * 1.55 + RIGHT * (i - 2) * 0.35
                )
                for i in range(5)
            ]
        )
        self.play(FadeIn(col_t), *[GrowFromCenter(r) for r in rods], run_time=1.5)
        self.wait(d[7] - 1.5)

        col_o = Text("1s", font_size=26, color=GREEN).move_to(RIGHT * 3.5 + DOWN * 0.8)
        ones = VGroup(
            *[
                Square(side_length=0.28, color=GREEN, fill_opacity=0.65, stroke_width=2).shift(
                    RIGHT * 3.5 + DOWN * 1.5 + RIGHT * (i - 0.5) * 0.34
                )
                for i in range(2)
            ]
        )
        self.play(FadeIn(col_o), *[GrowFromCenter(o) for o in ones], run_time=1.5)
        self.wait(d[8] - 1.5)

        recap = Text("Same digits, different places!", font_size=30, color=BLUE_B)
        recap.to_edge(DOWN, buff=0.45)
        box = SurroundingRectangle(VGroup(big, flats, rods, ones), color=BLUE, buff=0.25)
        self.play(Create(box), FadeIn(recap), run_time=1.2)
        self.wait(d[9] - 1.2 - 1.0)
        self.play(FadeOut(VGroup(title, sub, big, col_h, col_t, col_o, flats, rods, ones, box, recap)), run_time=0.5)
        self.wait(0.5)
