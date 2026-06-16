from manim import *


class MentalMathStrategiesScene(Scene):
    D = [6.4, 9.69, 11.49, 9.07, 10.96, 7.89, 9.6, 7.94, 7.82, 9.57]

    def construct(self):
        d = self.D

        t0 = Text("Mental math: reshape the problem", font_size=34, color=BLUE)
        self.play(Write(t0), run_time=0.7)
        self.wait(d[0] - 0.7)

        self.play(FadeOut(t0), run_time=0.5)
        b1 = Text("Break apart", font_size=30, color=YELLOW).to_edge(UP).shift(LEFT * 3)
        ex1 = Text("8 + 5 = 8 + (2 + 3)", font_size=28).next_to(b1, DOWN, buff=0.4)
        self.play(Write(b1), Write(ex1), run_time=0.8)
        self.wait(d[1] - 0.8 - 0.5)

        self.play(Indicate(ex1, color=WHITE, scale_factor=1.05), run_time=0.65)
        self.wait(d[2] - 0.65)

        self.play(FadeOut(ex1), run_time=0.45)
        b2 = Text("Compensation", font_size=30, color=TEAL).move_to(UP * 0.8)
        ex2 = Text("47 + 29 → 50 + 26", font_size=28).next_to(b2, DOWN, buff=0.35)
        self.play(Write(b2), Write(ex2), run_time=0.75)
        self.wait(d[3] - 0.75 - 0.45)

        self.play(FadeOut(b1), run_time=0.4)
        bal = Text("+3 here, −3 there → same sum", font_size=26).to_edge(DOWN)
        self.play(Write(bal), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.4)

        self.play(FadeOut(bal), FadeOut(ex2), run_time=0.5)
        b3 = Text("Compatible numbers", font_size=30, color=GREEN).move_to(UP * 0.8)
        ex3 = Text("1200 ÷ 24  (think 12 ÷ 24 …)", font_size=26).next_to(b3, DOWN, buff=0.35)
        self.play(Write(b3), Write(ex3), run_time=0.7)
        self.wait(d[5] - 0.7 - 0.5)

        self.play(FadeOut(b2), run_time=0.45)
        est = Text("Estimate first → sanity check", font_size=28).to_edge(DOWN)
        self.play(Write(est), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.45)

        self.play(FadeOut(est), run_time=0.5)
        mix = Text("Mix strategies — no paper needed", font_size=28)
        self.play(Write(mix), run_time=0.6)
        self.wait(d[7] - 0.6 - 0.5)

        self.play(FadeOut(mix), FadeOut(ex3), run_time=0.5)
        prac = Text("Practice → confident shortcuts", font_size=28, color=GOLD)
        self.play(Write(prac), run_time=0.6)
        self.wait(d[8] - 0.6 - 0.5)

        self.play(FadeOut(prac), FadeOut(b3), run_time=0.5)
        core = Text("Core idea: flexible decomposition", font_size=30)
        self.play(Write(core), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5 - 0.55 - 0.5)

        self.play(FadeOut(core), run_time=0.55)
        self.wait(0.5)
