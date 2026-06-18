from manim import *


class LongDivisionScene(Scene):
    D = [10.58, 10.39, 12.33, 10.46, 10.58, 10.89, 8.11, 9.88, 9.12, 9.48]

    def construct(self):
        d = self.D

        title = Text("Long Division", font_size=40, color=BLUE)
        self.play(Write(title), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(title.animate.scale(0.35).to_edge(UP), run_time=0.55)
        divisor = Text("6", font_size=42).move_to(LEFT * 3.2 + UP * 0.35)
        bar_h = Line(LEFT * 2.3 + UP * 0.55, RIGHT * 1.2 + UP * 0.55, stroke_width=3)
        bar_v = Line(LEFT * 2.3 + UP * 0.55, LEFT * 2.3 + DOWN * 1.4, stroke_width=3)
        dividend = Text("258", font_size=42).next_to(bar_h, UP, buff=0.2).align_to(bar_h, RIGHT)
        self.play(FadeIn(divisor), Create(bar_h), Create(bar_v), Write(dividend), run_time=0.85)
        self.wait(d[1] - 0.55 - 0.85)

        qdig = Text("4", font_size=38, color=YELLOW).next_to(bar_h, UP, buff=0.55).shift(LEFT * 0.9)
        self.play(FadeIn(qdig), run_time=0.55)
        self.wait(d[2] - 0.55)

        mult_lbl = Text("6 × 4 = 24", font_size=30).move_to(DOWN * 0.5 + RIGHT * 0.2)
        self.play(Write(mult_lbl), run_time=0.65)
        self.wait(d[3] - 0.65)

        row = Text("24", font_size=36).move_to(LEFT * 0.3 + DOWN * 0.05)
        subln = Line(LEFT * 1.5 + DOWN * 0.35, RIGHT * 0.8 + DOWN * 0.35)
        self.play(Write(row), Create(subln), run_time=0.7)
        self.wait(d[4] - 0.7)

        rem1 = Text("1", font_size=36, color=GREEN).move_to(LEFT * 0.85 + DOWN * 0.75)
        self.play(FadeIn(rem1), run_time=0.55)
        self.wait(d[5] - 0.55)

        bd = Text("8", font_size=36).next_to(rem1, RIGHT, buff=0.12)
        self.play(FadeIn(bd), run_time=0.55)
        self.wait(d[6] - 0.55)

        cycle = Text("÷  ×  −  ↓", font_size=32, color=TEAL).to_edge(DOWN)
        self.play(Write(cycle), run_time=0.65)
        self.wait(d[7] - 0.65)

        done = Text("Repeat until finished", font_size=30).move_to(UP * 2.3)
        self.play(FadeIn(done), run_time=0.6)
        self.wait(d[8] - 0.6)

        self.play(FadeOut(done), run_time=0.5)
        rhythm = Text("Divide · Multiply · Subtract · Bring down", font_size=28, color=GOLD)
        rhythm.to_edge(DOWN).shift(UP * 0.5)
        self.play(Write(rhythm), run_time=0.75)
        self.wait(d[9] - 0.5 - 0.75 - 0.55 - 0.5)

        self.play(
            FadeOut(rhythm), FadeOut(cycle), FadeOut(bd), FadeOut(rem1), FadeOut(row),
            FadeOut(subln), FadeOut(mult_lbl), FadeOut(qdig), FadeOut(dividend),
            FadeOut(divisor), FadeOut(bar_h), FadeOut(bar_v), FadeOut(title), run_time=0.55,
        )
        self.wait(0.5)
