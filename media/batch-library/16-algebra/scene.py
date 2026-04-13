from manim import *

class LinearEquationScaleScene(Scene):
    D = [7.99, 3.91, 6.74, 9.36, 8.23, 7.68, 6.12]

    def construct(self):
        d = self.D

        title = Text("Solving Linear Equations", font_size=42, color=BLUE)
        sub = Text("Balance the Scale", font_size=28, color=GREY_B).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(sub), run_time=3.0)
        self.wait(d[0] - 3.0)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.5)

        # seg_01: "2x + 3 = 11"
        eq = MathTex(r"2x + 3 = 11", font_size=44, color=YELLOW).to_edge(UP, buff=0.5)
        self.play(Write(eq), run_time=2.0)
        self.wait(d[1] - 2.0)
        self.wait(0.6)

        # seg_02: Scale visualization
        fulcrum = Triangle(color=WHITE, fill_opacity=0.3).scale(0.3).shift(DOWN * 1.5)
        beam = Line(LEFT * 3.5, RIGHT * 3.5, color=WHITE, stroke_width=3).shift(DOWN * 1.0)
        left_plate = Rectangle(width=2.5, height=0.15, color=BLUE, fill_opacity=0.5).shift(LEFT * 2.5 + DOWN * 1.0)
        right_plate = Rectangle(width=2.5, height=0.15, color=RED, fill_opacity=0.5).shift(RIGHT * 2.5 + DOWN * 1.0)
        left_label = MathTex(r"2x + 3", font_size=30, color=BLUE).next_to(left_plate, UP, buff=0.3)
        right_label = MathTex(r"11", font_size=30, color=RED).next_to(right_plate, UP, buff=0.3)

        self.play(Create(fulcrum), Create(beam), Create(left_plate), Create(right_plate), run_time=2.5)
        self.play(Write(left_label), Write(right_label), run_time=2.0)
        self.wait(d[2] - 4.5)

        # seg_03: Subtract 3 from both sides
        self.wait(0.8)
        step1 = MathTex(r"-3", font_size=28, color=ORANGE)
        step1_l = step1.copy().next_to(left_plate, DOWN, buff=0.3)
        step1_r = step1.copy().next_to(right_plate, DOWN, buff=0.3)
        self.play(FadeIn(step1_l), FadeIn(step1_r), run_time=1.5)
        new_left = MathTex(r"2x", font_size=30, color=BLUE)
        new_right = MathTex(r"8", font_size=30, color=RED)
        new_left.move_to(left_label)
        new_right.move_to(right_label)
        eq2 = MathTex(r"2x = 8", font_size=44, color=YELLOW).to_edge(UP, buff=0.5)
        self.play(Transform(left_label, new_left), Transform(right_label, new_right),
                  Transform(eq, eq2), FadeOut(step1_l), FadeOut(step1_r), run_time=3.0)
        self.wait(d[3] - 5.3)

        # seg_04: Divide by 2
        step2 = MathTex(r"\div 2", font_size=28, color=ORANGE)
        step2_l = step2.copy().next_to(left_plate, DOWN, buff=0.3)
        step2_r = step2.copy().next_to(right_plate, DOWN, buff=0.3)
        self.play(FadeIn(step2_l), FadeIn(step2_r), run_time=1.5)
        final_left = MathTex(r"x", font_size=34, color=GREEN)
        final_right = MathTex(r"4", font_size=34, color=GREEN)
        final_left.move_to(left_label)
        final_right.move_to(right_label)
        eq3 = MathTex(r"x = 4", font_size=48, color=GREEN).to_edge(UP, buff=0.5)
        self.play(Transform(left_label, final_left), Transform(right_label, final_right),
                  Transform(eq, eq3), FadeOut(step2_l), FadeOut(step2_r), run_time=3.0)
        self.wait(d[4] - 4.5)
        self.wait(0.6)

        # seg_05: Check
        self.play(*[FadeOut(m) for m in self.mobjects if m != eq], run_time=0.5)
        check = VGroup(
            MathTex(r"2(4) + 3", font_size=34),
            MathTex(r"= 8 + 3", font_size=34),
            MathTex(r"= 11 \;\checkmark", font_size=34, color=GREEN),
        ).arrange(RIGHT, buff=0.3).shift(DOWN * 0.5)
        self.play(Write(check), run_time=3.5)
        self.wait(d[5] - 4.0)

        # seg_06: takeaway
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        takeaway = Text("Keep the scale balanced → find the answer", font_size=30, color=BLUE)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.0)
        self.wait(d[6] - 2.6)
        self.play(FadeOut(takeaway), run_time=0.5)
