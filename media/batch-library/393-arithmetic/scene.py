from manim import *


class WeightedAverageScene(Scene):
    D = [8.41, 7.67, 6.48, 5.92, 8.04, 9.24, 7.12, 7.49, 8.5, 7.49]

    def construct(self):
        d = self.D

        t0 = Text("Weighted average: some values count more", font_size=30, color=BLUE)
        self.play(Write(t0), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(FadeOut(t0), run_time=0.5)
        beam = Line(LEFT * 3.2, RIGHT * 3.2, stroke_width=6).move_to(UP * 0.2)
        ful = Triangle(fill_opacity=0.6, color=GRAY).scale(0.25).rotate(PI).next_to(beam, DOWN, buff=0)
        self.play(Create(beam), GrowFromCenter(ful), run_time=0.75)
        self.wait(d[1] - 0.75 - 0.5)

        w_big = Rectangle(width=0.9, height=1.2, color=RED, fill_opacity=0.6).next_to(beam, UP, buff=0.05).shift(LEFT * 1.8)
        lbl_b = Text("big W", font_size=22).move_to(w_big.get_center())
        self.play(FadeIn(w_big), FadeIn(lbl_b), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.5)

        w_sm = Rectangle(width=0.55, height=0.75, color=BLUE, fill_opacity=0.6).next_to(beam, UP, buff=0.05).shift(RIGHT * 1.8)
        lbl_s = Text("small w", font_size=20).move_to(w_sm.get_center())
        self.play(FadeIn(w_sm), FadeIn(lbl_s), run_time=0.6)
        self.wait(d[3] - 0.6 - 0.5)

        self.play(beam.animate.rotate(-0.12, about_point=ful.get_top()), run_time=0.55)
        eqw = Text("Equal weights → plain average", font_size=26).to_edge(DOWN)
        self.play(Write(eqw), run_time=0.65)
        self.wait(d[4] - 0.55 - 0.65 - 0.5)

        self.play(FadeOut(eqw), run_time=0.5)
        form = Text("Σ (value × weight) ÷ Σ weight", font_size=28).move_to(DOWN * 1.8)
        self.play(Write(form), run_time=0.85)
        self.wait(d[5] - 0.85 - 0.5)

        self.play(FadeOut(form), run_time=0.5)
        fair = Text("Balance finds the fair blend point", font_size=28, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(Write(fair), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(fair), run_time=0.5)
        grades = Text("Exams, surveys, weighted rubrics", font_size=28).to_edge(DOWN, buff=0.5)
        self.play(Write(grades), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(grades), run_time=0.5)
        units = Text("Weights: counts, percents, or points", font_size=26).to_edge(DOWN, buff=0.5)
        self.play(Write(units), run_time=0.75)
        self.wait(d[8] - 0.75 - 0.5)

        self.play(FadeOut(units), run_time=0.5)
        one = Text("One number summarizes mixed importance", font_size=28, color=GOLD).to_edge(DOWN, buff=0.5)
        self.play(Write(one), run_time=0.7)
        self.wait(d[9] - 0.7 - 0.5 - 0.55 - 0.5)

        self.play(
            FadeOut(one), FadeOut(w_big), FadeOut(lbl_b), FadeOut(w_sm), FadeOut(lbl_s),
            FadeOut(beam), FadeOut(ful), run_time=0.55,
        )
        self.wait(0.5)
