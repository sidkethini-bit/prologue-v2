from manim import *


class ExponentialVsLinearGrowthScene(Scene):
    D = [4.872, 6.072, 7.632, 4.848, 6.336, 7.464, 7.68]

    def construct(self):
        d = self.D

        # seg 0
        title = Text("Exponential vs linear growth", font_size=40, color=GOLD).to_edge(UP, buff=0.4)
        sub = Text("Side by side", font_size=28, color=GREY_A).next_to(title, DOWN, buff=0.25)
        self.play(Write(title), FadeIn(sub), run_time=2.2)
        self.wait(d[0] - 2.2)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.55)

        # seg 1 — linear: fixed amount each step
        lin_title = Text("Linear growth", font_size=36, color=BLUE).to_edge(UP)
        body = Text("Same amount added\nevery step", font_size=28, color=WHITE, line_spacing=1.1)
        body.next_to(lin_title, DOWN, buff=0.5)
        allow = Text("Fixed allowance each week", font_size=26, color=BLUE).to_edge(DOWN)
        self.play(Write(lin_title), run_time=1.2)
        self.play(Write(body), run_time=1.8)
        self.play(Write(allow), run_time=1.5)
        self.wait(d[1] - 4.5)
        self.play(FadeOut(lin_title), FadeOut(body), FadeOut(allow), run_time=0.55)

        # seg 2 — exponential: multiply each step
        exp_title = Text("Exponential growth", font_size=36, color=RED).to_edge(UP)
        body2 = Text("Same factor multiplied\nevery step", font_size=28, color=WHITE, line_spacing=1.1)
        body2.next_to(exp_title, DOWN, buff=0.5)
        pop = Text("Doubling each generation", font_size=26, color=RED).to_edge(DOWN)
        self.play(Write(exp_title), run_time=1.2)
        self.play(Write(body2), run_time=2.0)
        self.play(Write(pop), run_time=1.8)
        self.wait(d[2] - 5.0)
        self.play(FadeOut(exp_title), FadeOut(body2), FadeOut(pop), run_time=0.55)

        # seg 3 — linear graph
        ax_l = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 12, 2],
            x_length=5,
            y_length=3.5,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(LEFT * 0.2)
        lab = Text("Linear: steady slope", font_size=28, color=BLUE).next_to(ax_l, UP, buff=0.2)
        g = ax_l.plot(lambda x: 2 * x, x_range=[0, 5.5], color=BLUE, stroke_width=3)
        self.play(Create(ax_l), Write(lab), run_time=2.0)
        self.play(Create(g), run_time=1.2)
        self.wait(d[3] - 3.2)
        self.play(FadeOut(ax_l), FadeOut(lab), FadeOut(g), run_time=0.55)

        # seg 4 — exponential graph
        ax_e = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 40, 10],
            x_length=5,
            y_length=3.5,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(LEFT * 0.2)
        lab2 = Text("Exponential: bends up", font_size=28, color=RED).next_to(ax_e, UP, buff=0.2)
        ge = ax_e.plot(lambda x: min(1.6**x, 38), x_range=[0, 5.5], color=RED, stroke_width=3)
        self.play(Create(ax_e), Write(lab2), run_time=1.8)
        self.play(Create(ge), run_time=1.8)
        self.wait(d[4] - 3.6)
        self.play(FadeOut(ax_e), FadeOut(lab2), FadeOut(ge), run_time=0.55)

        # seg 5 — same axes
        ax_comb = Axes(
            x_range=[0, 8, 2],
            y_range=[0, 50, 10],
            x_length=7,
            y_length=4,
            axis_config={"include_numbers": True, "font_size": 22},
        ).move_to(DOWN * 0.15)
        ln = ax_comb.plot(lambda x: 5 * x, x_range=[0, 7.5], color=BLUE, stroke_width=3)
        ex = ax_comb.plot(lambda x: min(1.55**x * 2, 48), x_range=[0, 7.5], color=RED, stroke_width=3)
        t1 = Text("Linear", font_size=24, color=BLUE).move_to(LEFT * 3.2 + UP * 1.8)
        t2 = Text("Exponential", font_size=24, color=RED).move_to(RIGHT * 3.0 + UP * 2.2)
        cap = Text("Same axes — exponential wins eventually", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(Create(ax_comb), run_time=2.0)
        self.play(Create(ln), Write(t1), run_time=1.6)
        self.play(Create(ex), Write(t2), run_time=1.6)
        self.play(Write(cap), run_time=1.0)
        self.wait(d[5] - 6.2)
        self.play(FadeOut(ax_comb), FadeOut(ln), FadeOut(ex), FadeOut(t1), FadeOut(t2), FadeOut(cap), run_time=0.6)

        # seg 6 — takeaway
        big = Text("Linear adds a constant amount.", font_size=30, color=BLUE).move_to(UP * 0.7)
        big2 = Text("Exponential multiplies by a constant factor.", font_size=30, color=RED).move_to(DOWN * 0.2)
        self.play(Write(big), run_time=2.0)
        self.play(Write(big2), run_time=2.2)
        self.wait(d[6] - 4.2)
