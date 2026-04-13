from manim import *


class VariableMysteryBox202Scene(Scene):
    D = [5.67, 5.45, 6.24, 6.19, 5.64, 6.10, 6.22, 5.76, 5.16, 6.24]

    def construct(self):
        d = self.D

        title = Text("What is a variable?", font_size=40, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.7).to_edge(UP), run_time=0.5)
        clue = Text("A symbol stands in for a number", font_size=30).next_to(title, DOWN, buff=0.2)
        self.play(FadeIn(clue), run_time=0.5)
        self.wait(d[1] - 1.0)

        self.play(FadeOut(clue), run_time=0.5)
        mystery = MathTex(r"? + 2 = 7", font_size=44).shift(UP * 0.35)
        self.play(Write(mystery), run_time=0.65)
        q = Text("What hides in the box?", font_size=28, color=YELLOW).next_to(mystery, DOWN, buff=0.4)
        self.play(FadeIn(q), run_time=0.5)
        self.wait(d[2] - 0.65 - 0.5 - 0.5)

        self.play(FadeOut(q), run_time=0.5)
        try5 = MathTex(r"5 + 2 = 7", font_size=44, color=GREEN).move_to(mystery)
        self.play(ReplacementTransform(mystery, try5), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.5)

        self.play(FadeOut(try5), run_time=0.5)
        with_x = MathTex(r"x + 2 = 7", font_size=44).shift(UP * 0.35)
        self.play(Write(with_x), run_time=0.65)
        note = Text("Same slot, now named x", font_size=28).next_to(with_x, DOWN, buff=0.35)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(d[4] - 0.65 - 0.5 - 0.5)

        self.play(FadeOut(note), run_time=0.5)
        bad = MathTex(r"3 + 2 \neq 7", font_size=40, color=RED).move_to(with_x)
        self.play(ReplacementTransform(with_x, bad), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.5)

        self.play(FadeOut(bad), run_time=0.5)
        good = MathTex(r"5 + 2 = 7", font_size=44, color=GREEN).shift(UP * 0.35)
        self.play(Write(good), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(good), run_time=0.5)
        reuse = Text("Swap different test values in the same slot", font_size=28).shift(UP * 0.2)
        self.play(FadeIn(reuse), run_time=0.5)
        self.wait(d[7] - 0.5 - 0.5)

        self.play(FadeOut(reuse), run_time=0.5)
        var_word = Text("We call that placeholder a variable.", font_size=32, color=BLUE).shift(UP * 0.15)
        self.play(Write(var_word), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(var_word), run_time=0.5)
        recap = Text("One short equation, many number stories", font_size=30, color=GOLD).shift(UP * 0.1)
        self.play(FadeIn(recap), run_time=0.5)
        self.wait(d[9] - 0.5 - 0.5)

        self.play(FadeOut(recap), FadeOut(title), run_time=0.5)
        self.wait(0.5)
