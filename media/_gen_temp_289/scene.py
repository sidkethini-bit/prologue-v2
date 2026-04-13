from manim import *


class RegressionResidualScene(Scene):
    D = [6.648, 6.600, 6.504, 6.792, 6.456, 5.640, 6.720, 6.360, 6.648, 6.528]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        ax = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 6, 1],
            x_length=6.5,
            y_length=5,
            axis_config={"include_tip": False, "stroke_width": 2},
        ).shift(LEFT * 0.35 + DOWN * 0.15)

        pts_data = [(1, 1.2), (2, 2.4), (3, 2.9), (4, 4.5), (5, 4.8)]

        def yhat(x):
            return 0.35 + 0.92 * x

        dots = VGroup(*[Dot(ax.c2p(x, y), color=BLUE, radius=0.1) for x, y in pts_data])
        fit_line = Line(ax.c2p(0.5, yhat(0.5)), ax.c2p(5.5, yhat(5.5)), color=YELLOW, stroke_width=4)

        e = 0.0
        title = Text("Regression residuals", font_size=34, color=GOLD).to_edge(UP, buff=0.2)
        self.play(Write(title), run_time=0.65)
        e += 0.65
        self.wseg(0, e)

        e = 0.0
        self.play(Create(ax), run_time=0.7)
        e += 0.7
        self.play(*[FadeIn(d) for d in dots], run_time=0.85)
        e += 0.85
        self.wseg(1, e)

        e = 0.0
        self.play(Create(fit_line), run_time=0.75)
        e += 0.75
        self.wseg(2, e)

        e = 0.0
        res = VGroup()
        for x, y in pts_data:
            p0 = ax.c2p(x, y)
            p1 = ax.c2p(x, yhat(x))
            res.add(DashedLine(p0, p1, color=RED, stroke_width=3))
        self.play(*[Create(r) for r in res], run_time=0.85)
        e += 0.85
        self.wseg(3, e)

        e = 0.0
        cap = Text("Positive residual: point above the line", font_size=24, color=WHITE).to_edge(DOWN, buff=0.25)
        self.play(Write(cap), run_time=0.55)
        e += 0.55
        self.play(Indicate(res[3], scale_factor=1.05), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        cap2 = Text("Negative residual: point below the line", font_size=24, color=WHITE).move_to(cap)
        self.play(Transform(cap, cap2), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        self.play(Indicate(res[0], scale_factor=1.05), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        cap3 = Text("Even scatter suggests a linear model may fit", font_size=24, color=TEAL).move_to(cap)
        self.play(Transform(cap, cap3), run_time=0.55)
        e += 0.55
        self.play(Indicate(dots, scale_factor=1.08), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        cap4 = Text("Squared residuals average to mean squared error", font_size=24, color=WHITE).move_to(cap)
        self.play(Transform(cap, cap4), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Residuals make fit quality visible", font_size=28, color=GOLD).move_to(cap)
        self.play(Transform(cap, fin), run_time=0.55)
        e += 0.55
        self.play(Indicate(fit_line, scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(9, e)
        self.wait(0.5)
