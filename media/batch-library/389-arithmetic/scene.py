from manim import *


class SimplifyFractionGCFScene(Scene):
    D = [9.19, 8.39, 6.63, 8.04, 8.75, 8.31, 5.75, 7.51, 7.16, 6.63]

    def construct(self):
        d = self.D

        intro = Text("Simplest form", font_size=38, color=BLUE)
        self.play(Write(intro), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(FadeOut(intro), run_time=0.5)
        gcf = Text("GCF = greatest common factor", font_size=30)
        self.play(Write(gcf), run_time=0.8)
        self.wait(d[1] - 0.8 - 0.5)

        self.play(FadeOut(gcf), run_time=0.5)
        frac_a = MathTex(r"\frac{12}{18}", font_size=68)
        self.play(Write(frac_a), run_time=0.7)
        self.wait(d[2] - 0.7 - 0.5)

        six = Text("÷ 6", font_size=32, color=YELLOW).next_to(frac_a, RIGHT, buff=0.4)
        self.play(FadeIn(six), run_time=0.55)
        frac_b = MathTex(r"\frac{2}{3}", font_size=68, color=GREEN).move_to(frac_a)
        self.play(ReplacementTransform(frac_a, frac_b), FadeOut(six), run_time=0.85)
        self.wait(d[3] - 0.55 - 0.85)

        note = Text("Same value — equivalent fraction", font_size=28).to_edge(DOWN)
        self.play(Write(note), run_time=0.7)
        self.wait(d[4] - 0.7)

        self.play(FadeOut(note), run_time=0.5)
        both = Text("Divide top and bottom together", font_size=28)
        self.play(Write(both), run_time=0.7)
        self.wait(d[5] - 0.7 - 0.5)

        self.play(FadeOut(both), run_time=0.5)
        rep = Text("Repeat with any common factor", font_size=28, color=TEAL)
        self.play(Write(rep), run_time=0.7)
        self.wait(d[6] - 0.7 - 0.5)

        self.play(FadeOut(rep), run_time=0.5)
        one = Text("GCF = 1 → fully simplified", font_size=30, color=GREEN)
        self.play(Write(one), run_time=0.7)
        self.wait(d[7] - 0.7 - 0.5)

        self.play(FadeOut(one), FadeOut(frac_b), run_time=0.55)
        easy = Text("Smaller numbers, easier work", font_size=30)
        self.play(Write(easy), run_time=0.7)
        self.wait(d[8] - 0.7 - 0.55)

        self.play(FadeOut(easy), run_time=0.5)
        recap = Text("÷ GCF on top and bottom", font_size=34, color=GOLD)
        self.play(Write(recap), run_time=0.7)
        self.wait(d[9] - 0.7 - 0.5 - 0.55 - 0.5)

        self.play(FadeOut(recap), run_time=0.55)
        self.wait(0.5)
