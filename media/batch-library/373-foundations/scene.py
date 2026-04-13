from manim import *


class DirectProofScene(Scene):
    D = [4.92, 4.85, 5.0, 4.92, 4.25, 5.0, 4.78, 5.38, 4.55, 4.85]

    def construct(self):
        d = self.D
        t0 = Text("Direct proof", font_size=46, color=BLUE)
        h0 = Text("Start from hypotheses", font_size=32).next_to(t0, DOWN, buff=0.4)
        self.play(Write(t0), run_time=1.2)
        self.play(FadeIn(h0), run_time=0.55)
        self.wait(d[0] - 1.75)

        self.play(FadeOut(h0), run_time=0.25)
        g1 = Text("Goal: reach the conclusion", font_size=34, color=GREEN)
        g1.next_to(t0, DOWN, buff=0.35)
        self.play(FadeIn(g1), run_time=0.6)
        self.wait(d[1] - 0.6 - 0.25)

        self.play(FadeOut(g1), run_time=0.25)
        step = Text("Each line follows from the previous", font_size=30)
        step.next_to(t0, DOWN, buff=0.35)
        self.play(Write(step), run_time=0.75)
        self.wait(d[2] - 0.75 - 0.25)

        self.play(FadeOut(step), FadeOut(t0), run_time=0.35)
        hyp = Text("Hypothesis", font_size=32, color=YELLOW)
        con = Text("Conclusion", font_size=32, color=GREEN)
        arr = Arrow(LEFT * 2.5, RIGHT * 2.5, buff=0, color=WHITE)
        path = VGroup(hyp, arr, con).arrange(RIGHT, buff=0.35)
        self.play(FadeIn(hyp), Create(arr), FadeIn(con), run_time=0.85)
        self.wait(d[3] - 0.85 - 0.35)

        self.play(FadeOut(path), run_time=0.3)
        assume = Text("Assume: …", font_size=36, color=YELLOW)
        self.play(Write(assume), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.3)

        self.play(assume.animate.shift(UP * 1.2), run_time=0.45)
        m1 = MathTex(r"\Rightarrow", font_size=56).shift(DOWN * 0.15)
        l1 = Text("use a definition or axiom", font_size=26).next_to(m1, DOWN)
        self.play(FadeIn(m1), FadeIn(l1), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.45)

        l2 = Text("no skipped leaps", font_size=28, color=RED)
        l2.next_to(m1, DOWN)
        self.play(FadeOut(l1), FadeIn(l2), run_time=0.5)
        self.wait(d[6] - 0.5)

        self.play(FadeOut(l2), FadeOut(m1), run_time=0.35)
        done = Text("Last line = statement to prove", font_size=30, color=GREEN)
        done.next_to(assume, DOWN, buff=0.9)
        self.play(Write(done), run_time=0.75)
        self.wait(d[7] - 0.75 - 0.35)

        self.play(FadeOut(done), run_time=0.25)
        chk = Text("Every step checkable", font_size=32)
        self.play(Write(chk), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.25)

        self.play(FadeOut(chk), FadeOut(assume), run_time=0.35)
        fin = Text("Transparent logical chain", font_size=36, color=BLUE)
        self.play(Write(fin), run_time=0.75)
        self.wait(d[9] - 0.75 - 0.35)

        self.play(FadeOut(fin), run_time=0.35)
        self.wait(0.5)
