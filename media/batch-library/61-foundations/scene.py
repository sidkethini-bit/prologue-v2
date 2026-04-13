from manim import *


class FibonacciRecursiveScene(Scene):
    D = [4.8, 4.72, 5.02, 6.22, 4.35, 4.42, 4.72, 5.02, 5.1, 6.6]

    def construct(self):
        d = self.D
        title = Text("Fibonacci: a recursive definition", font_size=36, color=BLUE)
        self.play(Write(title), run_time=1.5)
        self.wait(d[0] - 1.5)

        self.play(title.animate.scale(0.45).to_corner(UL), run_time=0.6)
        seed = VGroup(
            Text("F1 = 1", font_size=38),
            Text("F2 = 1", font_size=38),
        ).arrange(DOWN, buff=0.25).shift(UP * 0.8)
        self.play(Write(seed[0]), run_time=0.9)
        self.play(Write(seed[1]), run_time=0.9)
        self.wait(d[1] - 0.9 - 0.9 - 0.6)

        rule = Text("Fn = Fn-1 + Fn-2", font_size=36, color=YELLOW).next_to(seed, DOWN, buff=0.5)
        self.play(Write(rule), run_time=1.4)
        self.wait(d[2] - 1.4)

        self.play(FadeOut(seed), FadeOut(rule), run_time=0.4)
        viz = Text("Squares whose sides follow Fibonacci", font_size=28, color=TEAL).to_edge(UP)
        self.play(Write(viz), run_time=1.2)
        self.wait(d[3] - 1.2 - 0.4)

        s = 0.55
        sq1 = Square(s, color=RED, fill_opacity=0.35).align_to(ORIGIN, DL).shift(LEFT * 1.1 + DOWN * 0.2)
        sq2 = Square(s, color=ORANGE, fill_opacity=0.35).next_to(sq1, RIGHT, buff=0)
        self.play(Create(sq1), run_time=0.7)
        self.play(Create(sq2), run_time=0.7)
        self.wait(d[4] - 0.7 - 0.7)

        sq3 = Square(2 * s, color=YELLOW, fill_opacity=0.35).next_to(VGroup(sq1, sq2), DOWN, buff=0)
        self.play(Create(sq3), run_time=1.0)
        self.wait(d[5] - 1.0)

        sq4 = Square(3 * s, color=GREEN, fill_opacity=0.35).next_to(VGroup(sq2, sq3), RIGHT, buff=0)
        self.play(Create(sq4), run_time=1.0)
        self.wait(d[6] - 1.0)

        brace_w = Brace(VGroup(sq3, sq4), DOWN)
        btxt = Text("new side = sum of previous two sides", font_size=22).next_to(brace_w, DOWN, buff=0.12)
        self.play(Create(brace_w), Write(btxt), run_time=1.3)
        self.wait(d[7] - 1.3)

        self.play(Indicate(VGroup(sq3, sq4), color=BLUE), run_time=0.8)
        rec = Text("same recursion in geometry", font_size=26).to_edge(DOWN)
        self.play(Write(rec), run_time=0.9)
        self.wait(d[8] - 0.8 - 0.9)

        all_sq = VGroup(sq1, sq2, sq3, sq4, brace_w, btxt)
        fin = Text("Build the next stage from the last two", font_size=30, color=WHITE)
        self.play(FadeOut(viz), Write(fin), run_time=1.2)
        self.play(Indicate(all_sq, scale_factor=1.02), run_time=0.8)
        self.wait(max(0.1, d[9] - 1.2 - 0.8 - 0.5 - 0.5))
        self.play(FadeOut(VGroup(title, all_sq, rec, fin)), run_time=0.5)
        self.wait(0.5)
