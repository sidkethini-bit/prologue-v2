from manim import *


class SyntheticDivisionScene(Scene):
    D = [8.40, 7.80, 7.27, 6.99, 6.91, 7.27, 6.63, 7.11, 7.80, 7.65]

    def construct(self):
        d = self.D
        title = Text("Synthetic division shortcut", font_size=36, color=BLUE)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(FadeOut(title), run_time=0.5)
        c = MathTex(r"c=2", font_size=34).shift(LEFT * 4 + UP * 1.8)
        row = MathTex(r"1,\,-5,\,6", font_size=36).shift(UP * 0.35)
        bar = Line(LEFT * 3.2 + UP * 0.05, RIGHT * 3.2 + UP * 0.05, stroke_width=2)
        self.play(Write(c), Write(row), Create(bar), run_time=1.25)
        self.wait(d[1] - 1.75)

        a1 = MathTex(r"1", font_size=34).shift(LEFT * 2.2 + DOWN * 0.55)
        self.play(FadeIn(a1, shift=DOWN), run_time=0.65)
        ar1 = Arrow(LEFT * 1.5 + UP * 0.1, LEFT * 1.5 + DOWN * 0.45, buff=0.05, color=YELLOW)
        self.play(GrowFromCenter(ar1), run_time=0.55)
        self.wait(d[2] - 1.2)

        m1 = MathTex(r"2", font_size=32, color=YELLOW).shift(LEFT * 0.4 + DOWN * 0.55)
        self.play(FadeIn(m1), run_time=0.55)
        s1 = MathTex(r"-3", font_size=34).shift(RIGHT * 1.4 + DOWN * 0.55)
        self.play(FadeIn(s1, shift=LEFT), run_time=0.65)
        self.wait(d[3] - 1.2)

        ar2 = Arrow(RIGHT * 0.8 + UP * 0.1, RIGHT * 0.8 + DOWN * 0.45, buff=0.05, color=YELLOW)
        self.play(GrowFromCenter(ar2), run_time=0.55)
        m2 = MathTex(r"-6", font_size=32, color=YELLOW).shift(RIGHT * 2.8 + DOWN * 0.55)
        self.play(FadeIn(m2), run_time=0.55)
        s2 = MathTex(r"0", font_size=36, color=GREEN).shift(RIGHT * 4.2 + DOWN * 0.55)
        self.play(FadeIn(s2, shift=LEFT), run_time=0.65)
        self.wait(d[4] - 1.75)

        remt = Text("Last number = remainder", font_size=28, color=GREEN).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(remt), run_time=0.75)
        self.wait(d[5] - 0.75)

        quot = MathTex(r"x-3", font_size=34).next_to(remt, UP, buff=0.35)
        self.play(Write(quot), run_time=0.75)
        self.wait(d[6] - 0.75)

        fac = MathTex(r"x-2 \text{ is a factor}", font_size=30, color=YELLOW).next_to(quot, UP, buff=0.3)
        self.play(FadeIn(fac), run_time=0.75)
        self.wait(d[7] - 0.75)

        self.play(FadeOut(fac), run_time=0.5)
        fast = Text("Skip writing powers of x", font_size=28).next_to(quot, UP, buff=0.3)
        self.play(FadeIn(fast), run_time=0.75)
        self.wait(d[8] - 1.25)

        self.play(FadeOut(fast), run_time=0.5)
        tip = Text("Multiply by c, add, repeat", font_size=30).next_to(quot, UP, buff=0.3)
        self.play(FadeIn(tip), run_time=0.75)
        self.wait(d[9] - 1.25)

        self.play(
            FadeOut(tip),
            FadeOut(quot),
            FadeOut(remt),
            FadeOut(s2),
            FadeOut(m2),
            FadeOut(ar2),
            FadeOut(s1),
            FadeOut(m1),
            FadeOut(ar1),
            FadeOut(a1),
            FadeOut(bar),
            FadeOut(row),
            FadeOut(c),
            run_time=0.5,
        )
        self.wait(0.5)
