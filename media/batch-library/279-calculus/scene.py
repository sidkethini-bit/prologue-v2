from manim import *


class NewtonMethodScene(Scene):
    D = [6.91, 7.83, 7.80, 8.62, 7.30, 8.33, 7.99, 7.80, 8.09, 6.58]

    def construct(self):
        d = self.D
        title = Text("Newton's method", font_size=44, color=GOLD)
        self.play(Write(title), run_time=0.6)
        self.wait(d[0] - 0.6)

        self.play(title.animate.scale(0.45).to_edge(UP), run_time=0.5)
        ax = Axes(
            x_range=[-0.2, 2.4, 0.5],
            y_range=[-1.2, 2.2, 0.5],
            x_length=7.0,
            y_length=4.0,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.25)
        f = lambda x: x * x * x - x - 0.25
        fp = lambda x: 3 * x * x - 1
        graph = ax.plot(f, x_range=[0.15, 2.0], color=BLUE)
        self.play(Create(ax), Create(graph), run_time=0.85)
        self.wait(d[1] - 0.5 - 0.85)

        x0 = 1.65
        p0 = ax.c2p(x0, f(x0))
        dot0 = Dot(p0, color=YELLOW)
        self.play(FadeIn(dot0), run_time=0.5)
        self.wait(d[2] - 0.5 - 0.5)

        def tangent_line(x_val):
            m = fp(x_val)
            y0 = f(x_val)
            return lambda x: y0 + m * (x - x_val)

        tan0 = ax.plot(tangent_line(x0), x_range=[0.2, 2.05], color=ORANGE)
        x1 = x0 - f(x0) / fp(x0)
        root_pt = ax.c2p(x1, 0)
        inter0 = Dot(root_pt, color=GREEN)
        self.play(Create(tan0), FadeIn(inter0), run_time=0.75)
        self.wait(d[3] - 0.5 - 0.75)

        self.play(FadeOut(tan0), run_time=0.5)
        new = MathTex(r"x_{\text{new}} = x - \dfrac{f(x)}{f'(x)}", font_size=30).to_edge(DOWN)
        self.play(Write(new), run_time=0.75)
        self.wait(d[4] - 0.5 - 0.75)

        self.play(FadeOut(new), run_time=0.5)
        x_curr = x1
        self.play(
            dot0.animate.move_to(ax.c2p(x_curr, f(x_curr))),
            inter0.animate.move_to(ax.c2p(x_curr, 0)),
            run_time=0.65,
        )
        tan1 = ax.plot(tangent_line(x_curr), x_range=[0.25, 1.95], color=ORANGE)
        x_next = x_curr - f(x_curr) / fp(x_curr)
        inter1 = Dot(ax.c2p(x_next, 0), color=GREEN)
        self.play(Create(tan1), FadeIn(inter1), run_time=0.75)
        self.wait(d[5] - 0.5 - 0.65 - 0.75)

        self.play(FadeOut(tan1), run_time=0.5)
        fast = Text("Good start → errors often shrink very fast", font_size=26).to_edge(DOWN)
        self.play(FadeIn(fast), run_time=0.6)
        self.wait(d[6] - 0.5 - 0.6)

        self.play(FadeOut(fast), run_time=0.5)
        bad = Text("Flat tangent or bad guess → may diverge", font_size=26, color=RED).to_edge(DOWN)
        self.play(FadeIn(bad), run_time=0.6)
        self.wait(d[7] - 0.5 - 0.6)

        self.play(FadeOut(bad), FadeOut(inter0), FadeOut(inter1), run_time=0.5)
        idea = Text("Linearize the curve, solve, repeat", font_size=28, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(idea), run_time=0.6)
        self.wait(d[8] - 0.5 - 0.6)

        self.play(FadeOut(idea), run_time=0.5)
        recap = MathTex(r"\text{Hop along tangents toward } f(x)=0", font_size=30).to_edge(DOWN)
        self.play(Write(recap), run_time=0.75)
        self.wait(d[9] - 0.5 - 0.75)

        self.play(FadeOut(title), FadeOut(ax), FadeOut(graph), FadeOut(dot0), FadeOut(recap), run_time=0.5)
        self.wait(0.5)
