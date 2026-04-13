from manim import *


class MathematicalModelingScene(Scene):
    D = [6.65, 6.05, 5.82, 6.72, 7.02, 6.12, 6.57, 5.82, 6.65, 6.72]

    def construct(self):
        d = self.D
        fs = 30

        h = Text("Modeling: fit a function to data", font_size=fs + 6)
        self.play(Write(h), run_time=0.7)
        self.wait(d[0] - 0.7)

        self.play(FadeOut(h), run_time=0.55)
        ax = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 8, 2],
            x_length=6,
            y_length=4,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.2)
        xl = Text("hours", font_size=22).next_to(ax.x_axis, DOWN)
        yl = Text("temperature", font_size=22).next_to(ax.y_axis, UP).rotate(PI / 2)
        pts = [(1, 2.2), (2, 3.0), (3, 4.1), (4, 4.6), (5, 6.0)]
        dots = VGroup(*[Dot(ax.c2p(px, py), color=YELLOW, radius=0.1) for px, py in pts])
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.75)
        self.play(LaggedStart(*[GrowFromCenter(dt) for dt in dots], lag_ratio=0.2), run_time=0.85)
        self.wait(d[1] - 0.75 - 0.85 - 0.55)

        self.play(FadeOut(xl), FadeOut(yl), run_time=0.55)
        fam = Text("Model family: line · quadratic · exponential …", font_size=24).to_edge(UP)
        self.play(FadeIn(fam), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.55)

        self.play(FadeOut(fam), run_time=0.55)
        line = ax.plot(lambda x: 0.9 * x + 1.1, x_range=[0.5, 5.5], color=BLUE)
        self.play(Create(line), run_time=0.75)
        ptxt = Text("2 knobs: slope & intercept", font_size=24, color=BLUE).to_edge(DOWN)
        self.play(FadeIn(ptxt), run_time=0.55)
        self.wait(d[3] - 0.75 - 0.55 - 0.55)

        self.play(FadeOut(ptxt), run_time=0.55)
        err = VGroup()
        for px, py in pts:
            ey = 0.9 * px + 1.1
            err.add(DashedLine(ax.c2p(px, py), ax.c2p(px, ey), color=GRAY_B))
        self.play(LaggedStart(*[Create(e) for e in err], lag_ratio=0.15), run_time=0.85)
        bal = Text("Tune until errors look balanced", font_size=24).to_edge(DOWN)
        self.play(FadeIn(bal), run_time=0.55)
        self.wait(d[4] - 0.85 - 0.55 - 0.55)

        self.play(FadeOut(bal), FadeOut(err), run_time=0.55)
        summ = Text("Imperfect fit still captures the trend", font_size=26, color=GREEN)
        self.play(FadeIn(summ), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.55)

        self.play(FadeOut(summ), run_time=0.55)
        curve = ax.plot(lambda x: 0.12 * x**2 + 0.5 * x + 1.2, x_range=[0.5, 5.5], color=RED)
        self.play(Transform(line, curve), run_time=0.85)
        flex = Text("Richer family → more bend", font_size=24, color=RED).to_edge(DOWN)
        self.play(FadeIn(flex), run_time=0.55)
        self.wait(d[6] - 0.85 - 0.55 - 0.55)

        self.play(FadeOut(flex), run_time=0.55)
        ctx = Text("Does this model make real-world sense?", font_size=26, color=YELLOW)
        self.play(Write(ctx), run_time=0.75)
        self.wait(d[7] - 0.75 - 0.55)

        self.play(FadeOut(ctx), run_time=0.55)
        trade = Text("Balance simplicity vs closeness to data", font_size=26)
        self.play(Write(trade), run_time=0.75)
        self.wait(d[8] - 0.75 - 0.55)

        self.play(FadeOut(trade), run_time=0.55)
        fin = Text("A fit turns scattered points into a usable rule", font_size=28)
        self.play(Write(fin), run_time=0.75)
        self.wait(d[9] - 0.75 - 0.55)

        self.play(FadeOut(fin), FadeOut(line), FadeOut(dots), FadeOut(ax), run_time=0.55)
        self.wait(0.5)
