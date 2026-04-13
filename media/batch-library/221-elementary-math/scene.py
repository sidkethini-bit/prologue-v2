from manim import *


class SubtractionBorrowScene(Scene):
    D = [6.07, 5.64, 5.26, 5.26, 6.63, 5.4, 5.59, 4.85, 7.37, 5.16]

    def construct(self):
        d = self.D

        title = Text("Subtraction with borrowing", font_size=34, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.5)
        self.wait(d[0] - 1.5)

        prob = MathTex("52", "-", "18", font_size=48).arrange(RIGHT, buff=0.35).next_to(title, DOWN, buff=0.4)
        self.play(Write(prob), run_time=1.5)
        self.wait(d[1] - 1.5)

        def ten_rod(pos):
            return Rectangle(width=0.22, height=1.0, color=ORANGE, fill_opacity=0.55, stroke_width=2).move_to(pos)

        def one_cube(pos):
            return Square(side_length=0.22, color=GREEN, fill_opacity=0.7, stroke_width=2).move_to(pos)

        top = LEFT * 0.5 + UP * 0.35
        fives = MathTex("52", font_size=34, color=YELLOW).next_to(top, UP, buff=0.75)
        tens5 = VGroup(*[ten_rod(top + RIGHT * (i - 2) * 0.3 + UP * 0.1) for i in range(5)])
        ones2 = VGroup(*[one_cube(top + RIGHT * (j - 0.5) * 0.26 + DOWN * 0.55) for j in range(2)])
        self.play(FadeIn(fives), *[GrowFromCenter(t) for t in tens5], *[GrowFromCenter(o) for o in ones2], run_time=1.5)
        self.wait(d[2] - 1.5)

        bottom = LEFT * 0.5 + DOWN * 1.35
        eights = MathTex("18", font_size=34, color=RED).next_to(bottom, DOWN, buff=0.65)
        tens1 = VGroup(*[ten_rod(bottom + UP * 0.1)])
        ones8 = VGroup(*[one_cube(bottom + RIGHT * (j - 3.5) * 0.26 + DOWN * 0.55) for j in range(8)])
        self.play(FadeIn(eights), *[GrowFromCenter(t) for t in tens1], *[GrowFromCenter(o) for o in ones8], run_time=1.5)
        self.wait(d[3] - 1.5)

        oops = Text("2 ones < 8 ones — borrow a ten!", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.95)
        self.play(Write(oops), Indicate(VGroup(ones2, tens5[-1]), scale_factor=1.08), run_time=1.5)
        self.wait(d[4] - 1.5)

        self.play(FadeOut(oops), FadeOut(tens5[-1]), FadeOut(ones2), run_time=0.5)
        new_ones = VGroup(*[one_cube(top + RIGHT * (j - 5.5) * 0.26 + DOWN * 0.55) for j in range(12)])
        tens4 = VGroup(*[ten_rod(top + RIGHT * (i - 1.5) * 0.3 + UP * 0.1) for i in range(4)])
        self.play(*[GrowFromCenter(t) for t in tens4], *[GrowFromCenter(o) for o in new_ones], run_time=1.5)
        self.wait(d[5] - 2.0)

        cross = Text("12 − 8 = 4 ones", font_size=26, color=WHITE).to_edge(DOWN, buff=1.0)
        four_ones = VGroup(*[one_cube(top + RIGHT * (k - 1.5) * 0.26 + DOWN * 0.55) for k in range(4)])
        self.play(Write(cross), FadeOut(new_ones), FadeIn(four_ones), run_time=1.5)
        self.wait(d[6] - 1.5)

        tens_note = Text("4 tens − 1 ten = 3 tens", font_size=26, color=WHITE).to_edge(DOWN, buff=1.0)
        self.play(ReplacementTransform(cross, tens_note), Indicate(tens4, scale_factor=1.05), Indicate(tens1, scale_factor=1.05), run_time=1.5)
        self.wait(d[7] - 1.5)

        ans = MathTex("= 34", font_size=50, color=GREEN).next_to(prob, RIGHT, buff=0.45)
        three_tens = VGroup(*[ten_rod(top + RIGHT * (i - 1) * 0.3 + UP * 0.1) for i in range(3)])
        self.play(
            FadeOut(tens_note),
            FadeOut(tens4),
            FadeOut(tens1),
            FadeOut(ones8),
            *[GrowFromCenter(t) for t in three_tens],
            Write(ans),
            run_time=1.5,
        )
        self.wait(d[8] - 1.5)

        recap = Text("Borrowing breaks a ten into ten ones.", font_size=26, color=GRAY_A)
        recap.next_to(ans, DOWN, buff=0.45)
        self.play(FadeIn(recap), run_time=1.0)
        self.wait(d[9] - 2.0)
        self.play(
            FadeOut(VGroup(title, prob, fives, eights, three_tens, four_ones, ans, recap)),
            run_time=0.5,
        )
        self.wait(0.5)
