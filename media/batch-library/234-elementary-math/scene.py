from manim import *


class Rounding234Scene(Scene):
    D = [6.35, 5.6, 5.9, 5.67, 5.53, 4.92, 5.23, 5.15, 5.23, 5.53]

    def construct(self):
        d = self.D

        t0 = Text("Rounding", font_size=48, color=BLUE)
        sub = Text("friendly nearby numbers", font_size=30, color=YELLOW).next_to(t0, DOWN)
        g0 = VGroup(t0, sub)
        self.play(Write(t0), run_time=1.0)
        self.play(FadeIn(sub), run_time=0.65)
        self.wait(d[0] - 1.0 - 0.65)

        self.play(FadeOut(g0), run_time=0.5)
        nl1 = NumberLine(
            x_range=[40, 50, 1],
            length=8,
            include_numbers=True,
            font_size=28,
            color=GRAY,
        ).shift(DOWN * 0.5)
        self.play(Create(nl1), run_time=1.0)
        self.wait(d[1] - 1.0 - 0.5)

        dot = Dot(nl1.n2p(47), color=RED, radius=0.14)
        lab = Text("47", font_size=32, color=RED).next_to(dot, UP, buff=0.2)
        self.play(FadeIn(dot), FadeIn(lab), run_time=0.75)
        self.wait(d[2] - 0.75 - 0.5)

        self.play(FadeOut(dot), FadeOut(lab), FadeOut(nl1), run_time=0.5)
        nl2 = NumberLine(
            x_range=[300, 400, 20],
            length=8,
            include_numbers=True,
            font_size=24,
            color=GRAY,
        ).shift(DOWN * 0.5)
        self.play(Create(nl2), run_time=1.0)
        self.wait(d[3] - 1.0 - 0.5)

        dot2 = Dot(nl2.n2p(340), color=ORANGE, radius=0.14)
        lab2 = Text("340", font_size=30, color=ORANGE).next_to(dot2, UP, buff=0.2)
        self.play(FadeIn(dot2), FadeIn(lab2), run_time=0.75)
        snap = Dot(nl2.n2p(300), color=GREEN, radius=0.14)
        l3 = Text("300", font_size=30, color=GREEN).next_to(snap, UP, buff=0.2)
        self.play(Transform(dot2, snap), Transform(lab2, l3), run_time=1.0)
        self.wait(d[4] - 0.75 - 1.0 - 0.5)

        self.play(FadeOut(nl2), FadeOut(dot2), FadeOut(lab2), run_time=0.5)
        ten = Text("Nearest 10: look at the ones digit", font_size=32, color=TEAL)
        self.play(Write(ten), run_time=1.0)
        self.wait(d[5] - 1.0 - 0.5)

        self.play(FadeOut(ten), run_time=0.5)
        hun = Text("Nearest 100: look at the tens digit", font_size=32, color=PURPLE)
        self.play(Write(hun), run_time=1.0)
        self.wait(d[6] - 1.0 - 0.5)

        self.play(FadeOut(hun), run_time=0.5)
        snap_txt = Text("Snap to the closer tick!", font_size=36, color=YELLOW)
        self.play(FadeIn(snap_txt), run_time=0.85)
        self.wait(d[7] - 0.85 - 0.5)

        self.play(FadeOut(snap_txt), run_time=0.5)
        est = Text("Rounding helps us estimate fast", font_size=32, color=BLUE_B)
        self.play(Write(est), run_time=1.0)
        self.wait(d[8] - 1.0 - 0.5)

        self.play(FadeOut(est), run_time=0.5)
        pr = Text("Practice on a number line!", font_size=36, color=GREEN)
        self.play(FadeIn(pr), run_time=0.85)
        self.wait(d[9] - 0.85 - 0.5)

        self.play(FadeOut(pr), run_time=0.5)
        self.wait(0.5)
