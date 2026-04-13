from manim import *


class AdditionRegroupScene(Scene):
    D = [5.93, 5.79, 5.23, 5.95, 5.93, 6.58, 5.31, 6.31, 5.86, 5.98]

    def construct(self):
        d = self.D

        title = Text("Addition with regrouping", font_size=36, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.5)
        self.wait(d[0] - 1.5)

        eq = MathTex("28", "+", "15", font_size=48).arrange(RIGHT, buff=0.35).next_to(title, DOWN, buff=0.45)
        self.play(Write(eq), run_time=1.5)
        self.wait(d[1] - 1.5)

        def ten_rod(pos):
            return Rectangle(width=0.22, height=1.0, color=ORANGE, fill_opacity=0.55, stroke_width=2).move_to(pos)

        def one_cube(pos):
            return Square(side_length=0.22, color=GREEN, fill_opacity=0.7, stroke_width=2).move_to(pos)

        left_anchor = LEFT * 3.0 + DOWN * 0.2
        la_28 = MathTex("28", font_size=30, color=YELLOW).next_to(left_anchor, UP, buff=0.85)
        tens_a = VGroup(*[ten_rod(left_anchor + RIGHT * i * 0.28 + UP * 0.15) for i in range(2)])
        ones_a = VGroup(*[one_cube(left_anchor + RIGHT * (j - 3.5) * 0.25 + DOWN * 0.55) for j in range(8)])
        self.play(FadeIn(la_28), *[GrowFromCenter(t) for t in tens_a], *[GrowFromCenter(o) for o in ones_a], run_time=1.5)
        self.wait(d[2] - 1.5)

        right_anchor = RIGHT * 1.0 + DOWN * 0.2
        la_15 = MathTex("15", font_size=30, color=TEAL).next_to(right_anchor, UP, buff=0.85)
        tens_b = VGroup(*[ten_rod(right_anchor + UP * 0.15)])
        ones_b = VGroup(*[one_cube(right_anchor + RIGHT * (j - 2) * 0.25 + DOWN * 0.55) for j in range(5)])
        self.play(FadeIn(la_15), *[GrowFromCenter(t) for t in tens_b], *[GrowFromCenter(o) for o in ones_b], run_time=1.5)
        self.wait(d[3] - 1.5)

        ones_merge = VGroup(*ones_a, *ones_b)
        carry_txt = Text("8 + 5 = 13 ones", font_size=28, color=WHITE).to_edge(DOWN, buff=1.0)
        self.play(Write(carry_txt), Indicate(ones_merge, scale_factor=1.05), run_time=1.5)
        self.wait(d[4] - 1.5)

        reg = Text("Regroup: 10 ones → 1 ten", font_size=28, color=YELLOW).to_edge(DOWN, buff=1.0)
        self.play(ReplacementTransform(carry_txt, reg), run_time=1.5)
        self.wait(d[5] - 1.5)

        self.play(FadeOut(ones_merge), FadeOut(tens_a), FadeOut(tens_b), FadeOut(reg), run_time=0.5)

        result_anchor = DOWN * 0.2
        final_tens = VGroup(*[ten_rod(result_anchor + RIGHT * (i - 1.5) * 0.3 + UP * 0.15) for i in range(4)])
        final_ones = VGroup(*[one_cube(result_anchor + RIGHT * (j - 0.5) * 0.25 + DOWN * 0.55) for j in range(3)])
        lbl = MathTex("43", font_size=40, color=YELLOW).next_to(result_anchor + UP * 1.4, UP, buff=0.2)
        self.play(*[GrowFromCenter(t) for t in final_tens], *[GrowFromCenter(o) for o in final_ones], FadeIn(lbl), run_time=1.5)
        self.wait(d[6] - 2.0)

        answer = MathTex("= 43", font_size=48, color=YELLOW).next_to(eq, RIGHT, buff=0.4)
        self.play(Write(answer), run_time=1.5)
        self.wait(d[7] - 1.5)

        tip = Text("Carry the new ten into the tens column!", font_size=26, color=GRAY_A)
        tip.next_to(answer, DOWN, buff=0.45)
        self.play(FadeIn(tip), run_time=1.5)
        self.wait(d[8] - 1.5)

        done = Text("You regrouped like a pro!", font_size=30, color=GREEN)
        done.move_to(UP * 0.4)
        self.play(FadeIn(done), run_time=1.0)
        self.wait(d[9] - 2.0)
        self.play(
            FadeOut(VGroup(title, eq, la_28, la_15, final_tens, final_ones, lbl, answer, tip, done)),
            run_time=0.5,
        )
        self.wait(0.5)
