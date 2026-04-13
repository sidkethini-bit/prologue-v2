from manim import *


class RadicalEquations239Scene(Scene):
    D = [7.06, 6.99, 7.87, 7.8, 7.25, 7.37, 7.01, 7.59, 6.6, 7.23]

    def construct(self):
        d = self.D

        head = Text("Radical equations", font_size=40, weight=BOLD).to_edge(UP)
        self.play(Write(head), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(head.animate.scale(0.6).to_edge(UP), run_time=0.65)
        iso = MathTex(r"\sqrt{x+2} = 3", font_size=44).shift(UP * 1.0)
        step1 = MathTex(r"x+2 = 9", font_size=38, color=YELLOW).next_to(iso, DOWN, buff=0.45)
        self.play(Write(iso), run_time=0.65)
        self.play(Write(step1), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65 - 0.65)

        self.play(FadeOut(step1), run_time=0.5)
        arr = Arrow(LEFT * 2.2 + UP * 0.2, RIGHT * 2.2 + UP * 0.2, buff=0, color=BLUE)
        sq = Text("Square both sides", font_size=28).next_to(arr, UP, buff=0.15)
        self.play(GrowFromCenter(arr), run_time=0.65)
        self.play(FadeIn(sq), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(arr), FadeOut(sq), run_time=0.5)
        bad = Text("Squaring can invent fake solutions", font_size=30, color=RED).shift(UP * 0.4)
        self.play(Write(bad), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.5)

        self.play(FadeOut(bad), run_time=0.5)
        chk = Text("Plug each candidate into the original equation", font_size=28).shift(UP * 0.35)
        self.play(Write(chk), run_time=0.65)
        ok = MathTex(r"\sqrt{7+2}=3 \ \checkmark", font_size=34, color=GREEN).shift(DOWN * 0.55)
        self.play(Write(ok), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(chk), FadeOut(ok), run_time=0.5)
        no = Text("Reject values that break equality or the domain", font_size=28).shift(UP * 0.3)
        self.play(FadeIn(no), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.5)

        self.play(FadeOut(no), run_time=0.5)
        flow = Text("Isolate → square → solve → check", font_size=32, color=BLUE).shift(UP * 0.25)
        self.play(Write(flow), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(flow), run_time=0.5)
        why = Text("Squaring forgets whether a root was positive or negative", font_size=26).shift(UP * 0.25)
        self.play(Write(why), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(why), run_time=0.5)
        dom = MathTex(r"x+2 \ge 0", font_size=36).shift(UP * 0.35)
        self.play(Write(dom), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(dom), run_time=0.5)
        must = Text("Checking separates true roots from algebra ghosts", font_size=28).shift(UP * 0.2)
        self.play(FadeIn(must), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(FadeOut(must), FadeOut(iso), FadeOut(head), run_time=0.5)
        self.wait(0.5)
