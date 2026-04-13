from manim import *


class DivisibilityRulesScene(Scene):
    D = [7.25, 6.13, 4.55, 6.05, 7.55, 7.78, 7.25, 7.25, 5.75, 6.43]

    def construct(self):
        d = self.D
        intro = Text("Divisibility rules: quick pattern checks", font_size=32)
        self.play(Write(intro), run_time=0.5)
        self.wait(d[0] - 0.5)

        self.play(FadeOut(intro), run_time=0.5)
        n2 = MathTex("1", "4", "8", font_size=56)
        n2.arrange(RIGHT, buff=0.15)
        box2 = SurroundingRectangle(n2[2], color=YELLOW, buff=0.1)
        r2 = Text("Divisible by 2: last digit even", font_size=28).to_edge(UP)
        self.play(Write(r2), Write(n2), Create(box2), run_time=0.5)
        self.wait(d[1] - 0.5)

        self.play(FadeOut(r2), FadeOut(n2), FadeOut(box2), run_time=0.5)
        n5 = MathTex("6", "3", "5", font_size=56)
        n5.arrange(RIGHT, buff=0.15)
        box5 = SurroundingRectangle(n5[2], color=GREEN, buff=0.1)
        r5 = Text("Divisible by 5: last digit 0 or 5", font_size=28).to_edge(UP)
        self.play(Write(r5), Write(n5), Create(box5), run_time=0.5)
        self.wait(d[2] - 0.5)

        self.play(FadeOut(r5), FadeOut(n5), FadeOut(box5), run_time=0.5)
        n10 = MathTex("4", "9", "0", font_size=56)
        n10.arrange(RIGHT, buff=0.15)
        box10 = SurroundingRectangle(n10[2], color=ORANGE, buff=0.1)
        r10 = Text("Divisible by 10: must end in 0", font_size=28).to_edge(UP)
        self.play(Write(r10), Write(n10), Create(box10), run_time=0.5)
        self.wait(d[3] - 0.5)

        self.play(FadeOut(r10), FadeOut(n10), FadeOut(box10), run_time=0.5)
        r3 = Text("Divisible by 3: digit sum is a multiple of 3", font_size=26).to_edge(UP)
        self.play(Write(r3), run_time=0.5)
        self.wait(d[4] - 0.5)

        self.play(FadeOut(r3), run_time=0.5)
        ex = MathTex("1+2+3=6", font_size=44)
        ex2 = Text("123 is divisible by 3", font_size=30, color=BLUE).next_to(ex, DOWN, buff=0.35)
        self.play(Write(ex), run_time=0.5)
        self.play(Write(ex2), run_time=0.5)
        self.wait(d[5] - 1.0)

        self.play(FadeOut(ex), FadeOut(ex2), run_time=0.5)
        r9 = Text("Divisible by 9: digit sum divisible by 9", font_size=26).to_edge(UP)
        self.play(Write(r9), run_time=0.5)
        self.wait(d[6] - 0.5)

        self.play(FadeOut(r9), run_time=0.5)
        ex9 = MathTex("7+2+9=18", font_size=44)
        ex9b = Text("729 works for 9", font_size=30, color=GREEN).next_to(ex9, DOWN, buff=0.35)
        self.play(Write(ex9), run_time=0.5)
        self.play(Write(ex9b), run_time=0.5)
        self.wait(d[7] - 1.0)

        self.play(FadeOut(ex9), FadeOut(ex9b), run_time=0.5)
        base = Text("Place value in base ten creates these patterns", font_size=26)
        self.play(Write(base), run_time=0.5)
        self.wait(d[8] - 0.5)

        self.play(FadeOut(base), run_time=0.5)
        use = Text("Use rules as a fast filter before harder arithmetic", font_size=26)
        self.play(Write(use), run_time=0.5)
        self.wait(d[9] - 0.5)

        self.play(FadeOut(use), run_time=0.5)
        self.wait(0.5)
