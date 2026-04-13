from manim import *


class SequenceLimits213Scene(Scene):
    D = [9.41, 8.59, 8.55, 8.98, 7.99, 8.81, 9.87, 7.87, 9.60, 8.45]

    def construct(self):
        d = self.D
        nl = NumberLine(
            x_range=[0, 1.2, 0.2],
            length=6,
            include_tip=True,
            include_numbers=True,
        ).shift(DOWN * 0.2)

        title = Text("Sequences: limit or not", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.58).to_edge(UP), run_time=0.65)
        self.play(Create(nl), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65)

        terms = [1.0, 1 / 2, 1 / 3, 1 / 4, 1 / 5, 1 / 6]
        dots = VGroup(*[Dot(nl.n2p(t), color=BLUE) for t in terms])
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.15), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.65)

        lim_line = DashedLine(nl.n2p(0) + UP * 0.15, nl.n2p(0) + DOWN * 0.15, color=YELLOW)
        lim_lbl = MathTex("0", font_size=32, color=YELLOW).next_to(lim_line, DOWN, buff=0.2)
        self.play(Create(lim_line), Write(lim_lbl), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.65)

        self.play(FadeOut(dots), FadeOut(lim_line), FadeOut(lim_lbl), run_time=0.5)
        div_dots = VGroup(*[Dot(nl.n2p(0.4 + 0.15 * i), color=RED) for i in range(5)])
        self.play(LaggedStart(*[FadeIn(d) for d in div_dots], lag_ratio=0.12), run_time=0.65)
        arr = Arrow(nl.n2p(1.0), nl.n2p(1.15), buff=0, color=RED)
        self.play(GrowFromCenter(arr), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(div_dots), FadeOut(arr), run_time=0.5)
        osc = VGroup(Dot(nl.n2p(0.35), color=GREEN), Dot(nl.n2p(0.65), color=GREEN))
        self.play(FadeIn(osc[0]), FadeIn(osc[1]), run_time=0.65)
        self.play(Indicate(osc), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(osc), run_time=0.5)
        pic = Text("Cluster vs spread: geometry matches definitions", font_size=26).shift(UP * 1.05)
        self.play(FadeIn(pic), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(pic), run_time=0.5)
        cmp = Text("Faster convergence = points jump closer sooner", font_size=26).shift(UP * 1.05)
        self.play(Write(cmp), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(cmp), run_time=0.5)
        mono = Text("Bounded decreasing sequences often converge", font_size=26).shift(UP * 1.0)
        self.play(Write(mono), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(mono), run_time=0.5)
        fin = Text("Plot first, then tighten with eps–N or monotone theorems", font_size=24).shift(UP * 1.0)
        self.play(FadeIn(fin), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(FadeOut(fin), FadeOut(nl), FadeOut(title), run_time=0.5)
        self.wait(0.5)
