from manim import *


class Units238Scene(Scene):
    D = [6.28, 5.98, 5.75, 5.23, 5.83, 5.45, 6.88, 5.53, 5.67, 6.28]

    def construct(self):
        d = self.D

        t0 = Text("Unit Conversions", font_size=44, color=BLUE)
        self.play(Write(t0), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(FadeOut(t0), run_time=0.5)
        ruler = Line(LEFT * 2.5, RIGHT * 2.5, color=YELLOW, stroke_width=6)
        inch = Text("12 in = 1 ft", font_size=36, color=GREEN).next_to(ruler, UP, buff=0.35)
        ex = Text("24 in = 2 ft", font_size=32, color=TEAL).next_to(ruler, DOWN, buff=0.35)
        self.play(Create(ruler), run_time=0.75)
        self.play(FadeIn(inch), run_time=0.65)
        self.play(FadeIn(ex), run_time=0.65)
        self.wait(d[1] - 0.75 - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(ruler), FadeOut(inch), FadeOut(ex), run_time=0.5)
        cup = VGroup(
            Arc(start_angle=PI, angle=PI, radius=0.45, color=BLUE_B, stroke_width=3),
            Line(LEFT * 0.45 + DOWN * 0.45, RIGHT * 0.45 + DOWN * 0.45, color=BLUE_B),
        )
        jug = Rectangle(width=1.2, height=1.5, color=TEAL, fill_opacity=0.35, stroke_width=3).shift(RIGHT * 2.2)
        gtxt = Text("16 cups = 1 gallon", font_size=32, color=YELLOW).to_edge(UP).shift(DOWN * 0.3)
        self.play(FadeIn(cup.shift(LEFT * 1.5)), run_time=0.65)
        self.play(FadeIn(jug), FadeIn(gtxt), run_time=0.75)
        self.wait(d[2] - 0.65 - 0.75 - 0.5)

        self.play(FadeOut(cup), FadeOut(jug), FadeOut(gtxt), run_time=0.5)
        half = Text("8 cups = ½ gallon", font_size=36, color=PINK)
        self.play(Write(half), run_time=1.0)
        self.wait(d[3] - 1.0 - 0.5)

        self.play(FadeOut(half), run_time=0.5)
        scale = Rectangle(width=2.8, height=0.5, color=GRAY, fill_opacity=0.4, stroke_width=2)
        kg = Text("1 kg = 1000 g", font_size=34, color=ORANGE).next_to(scale, UP, buff=0.35)
        self.play(FadeIn(scale), run_time=0.65)
        self.play(Write(kg), run_time=0.85)
        self.wait(d[4] - 0.65 - 0.85 - 0.5)

        self.play(FadeOut(scale), FadeOut(kg), run_time=0.5)
        two = Text("2 kg = 2000 g", font_size=34, color=GREEN)
        self.play(Write(two), run_time=1.0)
        self.wait(d[5] - 1.0 - 0.5)

        self.play(FadeOut(two), run_time=0.5)
        rule = Text("Bigger unit → divide or multiply by the rule", font_size=28, color=WHITE)
        self.play(FadeIn(rule), run_time=0.85)
        self.wait(d[6] - 0.85 - 0.5)

        self.play(FadeOut(rule), run_time=0.5)
        cmp = Text("Compare in the same unit!", font_size=34, color=GOLD)
        self.play(Write(cmp), run_time=1.0)
        self.wait(d[7] - 1.0 - 0.5)

        self.play(FadeOut(cmp), run_time=0.5)
        mem = Text("12 • 16 • 1000", font_size=40, color=PURPLE)
        self.play(FadeIn(mem), run_time=0.85)
        self.wait(d[8] - 0.85 - 0.5)

        self.play(FadeOut(mem), run_time=0.5)
        fin = Text("Cooking, science, daily life!", font_size=34, color=BLUE_B)
        self.play(Write(fin), run_time=1.0)
        self.wait(d[9] - 1.0 - 0.5)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
