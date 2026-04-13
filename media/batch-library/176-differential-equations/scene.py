from manim import *
import numpy as np

class ExpGrowthDecayScene(Scene):
    D = [9.34, 10.01, 8.59, 9.39, 8.86, 8.67, 8.93, 9.19, 7.95, 9.14]
    def construct(self):
        d = self.D
        title = Text("Exponential growth and decay", font_size=36, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        self.wait(d[0] - 0.55)

        law = MathTex(r"\frac{dP}{dt} = kP", font_size=40).shift(UP * 1.05)
        self.play(Write(law), run_time=0.55)
        self.wait(d[1] - 0.55)

        ax = Axes(
            x_range=[0, 3.2, 0.5],
            y_range=[0, 3.5, 0.5],
            x_length=7.5,
            y_length=3.8,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.55)
        xl = ax.get_x_axis_label("t")
        yl = ax.get_y_axis_label("P")

        grow = ax.plot(lambda t: 0.35 * np.exp(0.9 * t), x_range=[0, 3.1], color=GREEN, stroke_width=3.2)
        dec = ax.plot(lambda t: 2.8 * np.exp(-0.85 * t), x_range=[0, 3.1], color=RED, stroke_width=3.2)

        self.play(FadeOut(law), run_time=0.5)
        self.play(Create(ax), Write(xl), Write(yl), run_time=0.65)
        self.play(Create(grow), run_time=0.65)
        self.wait(d[2] - 0.5 - 0.65 - 0.65)

        self.play(Create(dec), run_time=0.65)
        self.wait(d[3] - 0.65)

        pop = Text("Population when k > 0", font_size=24, color=GREEN).shift(UP * 2.0 + LEFT * 2.8)
        nuc = Text("Radioactive decay when k < 0", font_size=24, color=RED).shift(UP * 2.0 + RIGHT * 2.5)
        self.play(FadeIn(pop), FadeIn(nuc), run_time=0.55)
        self.wait(d[4] - 0.55)

        self.play(FadeOut(pop), FadeOut(nuc), run_time=0.5)
        self.play(Indicate(grow, scale_factor=1.02), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(Indicate(dec, scale_factor=1.02), run_time=0.55)
        self.wait(d[6] - 0.55)

        note = Text("P0 scales vertically; k sets the time constant", font_size=24).to_edge(DOWN)
        self.play(FadeIn(note), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(note), run_time=0.5)
        slog = Text("Semi-log plots straighten exponentials", font_size=26).to_edge(DOWN)
        self.play(FadeIn(slog), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(FadeOut(slog), FadeOut(title), FadeOut(ax), FadeOut(xl), FadeOut(yl), FadeOut(grow), FadeOut(dec), run_time=0.55)
        fin = Text("Same ODE, opposite signs: grow vs fade", font_size=30).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
