from manim import *


class PiecewiseGraphScene(Scene):
    D = [7.66, 7.47, 6.94, 7.97, 7.99, 7.23, 7.27, 6.99, 7.06, 7.03]

    def construct(self):
        d = self.D
        title = Text("Piecewise functions", font_size=36, color=BLUE)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(FadeOut(title), run_time=0.5)
        ax = Axes(
            x_range=[-3, 3, 1],
            y_range=[-1, 4, 1],
            x_length=7,
            y_length=4.5,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.35)
        self.play(Create(ax), run_time=1.25)
        self.wait(d[1] - 1.75)

        p1 = ax.plot(lambda x: x + 1, x_range=[-3, 0], color=YELLOW)
        p2 = ax.plot(lambda x: -x + 2, x_range=[0, 3], color=GREEN)
        d_open = Circle(radius=0.1, color=YELLOW, stroke_width=3, fill_opacity=0)
        d_open.move_to(ax.c2p(0, 1))
        d_shut = Dot(ax.c2p(0, 2), radius=0.08, color=GREEN)
        self.play(Create(p1), Create(p2), Create(d_open), Create(d_shut), run_time=1.25)
        self.wait(d[2] - 1.25)

        vline = DashedLine(ax.c2p(0, -1), ax.c2p(0, 4), color=GRAY, stroke_width=2)
        self.play(Create(vline), run_time=0.65)
        self.wait(d[3] - 0.65)

        rule = MathTex(
            r"f(x)=\begin{cases}x+1 & x<0\\-x+2 & x\ge 0\end{cases}",
            font_size=28,
        ).to_edge(UP, buff=0.35)
        self.play(Write(rule), run_time=1.25)
        self.wait(d[4] - 1.25)

        self.play(Indicate(vline, scale_factor=1.02), run_time=0.75)
        self.wait(d[5] - 0.75)

        meet = Text("Pieces can meet at a breakpoint", font_size=26).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(meet), run_time=0.75)
        self.wait(d[6] - 0.75)

        self.play(FadeOut(meet), run_time=0.5)
        av = MathTex(r"|x| \text{ splits at }0", font_size=28).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(av), run_time=0.75)
        self.wait(d[7] - 1.25)

        self.play(FadeOut(av), run_time=0.5)
        dom = Text("Respect each piece's domain", font_size=28).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(dom), run_time=0.75)
        self.wait(d[8] - 1.25)

        self.play(FadeOut(dom), run_time=0.5)
        fin = Text("Local rules, one combined graph", font_size=28).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(fin), run_time=0.75)
        self.wait(d[9] - 1.25)

        self.play(
            FadeOut(fin),
            FadeOut(rule),
            FadeOut(vline),
            FadeOut(d_shut),
            FadeOut(d_open),
            FadeOut(p2),
            FadeOut(p1),
            FadeOut(ax),
            run_time=0.5,
        )
        self.wait(0.5)
