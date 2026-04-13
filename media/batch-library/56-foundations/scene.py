from manim import *


class ProofByContradictionScene(Scene):
    D = [6.05, 4.7, 5.53, 4.47, 5.67, 5.9, 4.78, 5.45, 4.55, 4.55]

    def construct(self):
        d = self.D

        # seg 0
        title = Text("Proof by contradiction", font_size=40, color=BLUE)
        title.to_edge(UP, buff=0.4)
        sub = Text("Assume the opposite, then find impossibility", font_size=28, color=WHITE)
        sub.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(sub), run_time=1.4)
        self.wait(d[0] - 2.9)
        self.play(FadeOut(sub), run_time=0.4)

        # seg 1
        bad = Text("Assume: this is a circle AND a square", font_size=30, color=RED)
        bad.next_to(title, DOWN, buff=0.55)
        self.play(Write(bad), run_time=1.6)
        self.wait(d[1] - 1.6)
        self.play(FadeOut(bad), run_time=0.35)

        # seg 2
        circ = Circle(radius=1.1, color=BLUE, stroke_width=4).shift(LEFT * 1.8)
        sq = Square(side_length=2.0, color=GREEN, stroke_width=4).shift(RIGHT * 1.8)
        c_lbl = Text("smooth loop", font_size=24, color=BLUE).next_to(circ, DOWN, buff=0.35)
        s_lbl = Text("four corners", font_size=24, color=GREEN).next_to(sq, DOWN, buff=0.35)
        self.play(Create(circ), Write(c_lbl), run_time=1.35)
        self.play(Create(sq), Write(s_lbl), run_time=1.35)
        self.wait(d[2] - 2.7)

        # seg 3 — paradox
        clash = Text("Cannot be both", font_size=36, color=YELLOW)
        clash.move_to(UP * 1.55)
        cross = VGroup(
            Line(UP * 0.45 + LEFT * 0.45, DOWN * 0.45 + RIGHT * 0.45, color=RED, stroke_width=5),
            Line(UP * 0.45 + RIGHT * 0.45, DOWN * 0.45 + LEFT * 0.45, color=RED, stroke_width=5),
        ).scale(1.3).move_to(ORIGIN)
        self.play(Write(clash), run_time=1.0)
        self.play(Indicate(circ, color=RED), Indicate(sq, color=RED), run_time=1.0)
        self.play(FadeIn(cross, scale=0.5), run_time=0.85)
        self.wait(d[3] - 2.85)
        self.play(FadeOut(clash), FadeOut(cross), run_time=0.4)

        # seg 4
        ok = Text("Reject the false assumption", font_size=32, color=GREEN)
        ok.move_to(UP * 0.5)
        self.play(Write(ok), run_time=1.3)
        self.wait(d[4] - 1.3)
        self.play(
            FadeOut(ok),
            FadeOut(circ),
            FadeOut(sq),
            FadeOut(c_lbl),
            FadeOut(s_lbl),
            FadeOut(title),
            run_time=0.55,
        )

        # seg 5
        contra = Text("Contradiction", font_size=44, color=RED)
        boom = Text("the assumption leads to nonsense", font_size=28, color=GREY_A)
        boom.next_to(contra, DOWN, buff=0.35)
        self.play(Write(contra), run_time=1.4)
        self.play(FadeIn(boom), run_time=1.2)
        self.wait(d[5] - 2.6)
        self.play(FadeOut(contra), FadeOut(boom), run_time=0.45)

        # seg 6
        powr = Text("Useful when a direct argument is unclear", font_size=30, color=WHITE)
        powr.move_to(ORIGIN)
        self.play(Write(powr), run_time=1.7)
        self.wait(d[6] - 1.7)
        self.play(FadeOut(powr), run_time=0.45)

        # seg 7
        key = Text("Goal: force something impossible from 'assume not'", font_size=28, color=GOLD)
        key.move_to(ORIGIN)
        self.play(Write(key), run_time=1.9)
        self.wait(d[7] - 1.9)
        self.play(FadeOut(key), run_time=0.45)

        # seg 8
        cla = Text("Classic tool in number theory proofs", font_size=30, color=TEAL)
        cla.move_to(ORIGIN)
        self.play(Write(cla), run_time=1.5)
        self.wait(d[8] - 1.5)
        self.play(FadeOut(cla), run_time=0.45)

        # seg 9
        recap = Text("Assume false, follow logic, discard if absurd", font_size=30, color=BLUE)
        recap.move_to(ORIGIN)
        self.play(Write(recap), run_time=1.6)
        self.wait(d[9] - 1.6)
        self.play(FadeOut(recap), run_time=0.45)

        self.wait(0.5)
