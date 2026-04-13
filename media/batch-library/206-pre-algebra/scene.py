from manim import *


class InverseOperations206Scene(Scene):
    D = [6.05, 6.03, 6.10, 4.92, 6.10, 5.64, 6.00, 6.12, 6.10, 6.63]

    def construct(self):
        d = self.D

        head = Text("Solve with inverse operations", font_size=36, weight=BOLD).to_edge(UP)
        self.play(Write(head), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(head.animate.scale(0.75).to_edge(UP), run_time=0.5)
        one = MathTex(r"x + 4 = 10", font_size=44).shift(UP * 0.35)
        self.play(Write(one), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.5)

        self.play(Indicate(one, scale_factor=1.05), run_time=0.5)
        step_a = MathTex(r"x + 4 - 4 = 10 - 4", font_size=36).next_to(one, DOWN, buff=0.45)
        self.play(Write(step_a), run_time=0.65)
        self.wait(d[2] - 0.5 - 0.65 - 0.5)

        self.play(FadeOut(step_a), run_time=0.5)
        sol1 = MathTex(r"x = 6", font_size=44, color=GREEN).move_to(one)
        self.play(ReplacementTransform(one, sol1), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.5)

        self.play(FadeOut(sol1), run_time=0.5)
        two = MathTex(r"2x - 3 = 11", font_size=42).shift(UP * 0.35)
        self.play(Write(two), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.5)

        step_b = MathTex(r"2x = 14", font_size=40, color=YELLOW).next_to(two, DOWN, buff=0.4)
        self.play(Write(step_b), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.5)

        step_c = MathTex(r"x = 7", font_size=44, color=GREEN).next_to(step_b, DOWN, buff=0.35)
        self.play(Write(step_c), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(step_c), FadeOut(step_b), FadeOut(two), run_time=0.5)
        peel = Text("Undo the last operation on x first, then the next", font_size=28).shift(UP * 0.2)
        self.play(FadeIn(peel), run_time=0.5)
        self.wait(d[7] - 0.5 - 0.5)

        self.play(FadeOut(peel), run_time=0.5)
        chk = MathTex(r"2(7) - 3 = 11 \ \checkmark", font_size=34, color=BLUE).shift(UP * 0.2)
        self.play(Write(chk), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(chk), run_time=0.5)
        fin = Text("Inverses peel away until x stands alone", font_size=30, color=GOLD).shift(UP * 0.15)
        self.play(FadeIn(fin), run_time=0.5)
        self.wait(d[9] - 0.5 - 0.5)

        self.play(FadeOut(fin), FadeOut(head), run_time=0.5)
        self.wait(0.5)
