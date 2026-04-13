from manim import *
import numpy as np

class StepDeltaScene(Scene):
    D = [9.75, 9.34, 8.33, 9.07, 9.22, 9.39, 9.12, 8.95, 8.76, 8.74]
    def construct(self):
        d = self.D
        title = Text("Heaviside and delta in ODEs", font_size=34, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        self.wait(d[0] - 0.55)

        ax = Axes(
            x_range=[-0.5, 2.5, 0.5],
            y_range=[-0.2, 1.35, 0.25],
            x_length=7.5,
            y_length=3.2,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.35)

        step_low = Line(ax.c2p(0, 0), ax.c2p(1, 0), color=BLUE, stroke_width=4)
        step_jump = Line(ax.c2p(1, 0), ax.c2p(1, 1), color=BLUE, stroke_width=4)
        step_high = Line(ax.c2p(1, 1), ax.c2p(2.3, 1), color=BLUE, stroke_width=4)
        Htxt = MathTex(r"H(t-1)", font_size=30, color=BLUE).next_to(ax, UP, buff=0.35)

        self.play(Create(ax), run_time=0.55)
        self.play(Create(step_low), Create(step_jump), Create(step_high), Write(Htxt), run_time=0.85)
        self.wait(d[1] - 0.55 - 0.85)

        cap = Text("Turns forcing on at the break time", font_size=24).to_edge(DOWN)
        self.play(FadeIn(cap), run_time=0.55)
        self.wait(d[2] - 0.55)

        self.play(FadeOut(cap), run_time=0.5)
        del_line = Line(ax.c2p(1, 0), ax.c2p(1, 1.15), color=RED, stroke_width=6)
        del_txt = MathTex(r"\delta", font_size=36, color=RED).next_to(del_line, RIGHT, buff=0.15)
        self.play(Create(del_line), FadeIn(del_txt), run_time=0.55)
        self.wait(d[3] - 0.55)

        ide = Text("Ideal impulse: unit area, zero width", font_size=24).shift(DOWN * 2.35)
        self.play(FadeIn(ide), run_time=0.55)
        self.wait(d[4] - 0.55)

        self.play(FadeOut(ide), run_time=0.5)
        rel = MathTex(r"\delta \approx H'", font_size=32).shift(UP * 2.05)
        self.play(Write(rel), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(rel), run_time=0.5)
        gr = Text("Green functions build responses from impulses", font_size=24).to_edge(DOWN)
        self.play(FadeIn(gr), run_time=0.55)
        self.wait(d[6] - 0.55)

        self.play(FadeOut(gr), run_time=0.5)
        lap = MathTex(r"\mathcal{L}\{\delta\} = 1", font_size=30).shift(UP * 2.05)
        self.play(Write(lap), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(lap), run_time=0.5)
        num = Text("Numerics smooth into steep ramps and spikes", font_size=24).to_edge(DOWN)
        self.play(FadeIn(num), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(
            FadeOut(title),
            FadeOut(ax),
            FadeOut(step_low),
            FadeOut(step_jump),
            FadeOut(step_high),
            FadeOut(Htxt),
            FadeOut(del_line),
            FadeOut(del_txt),
            FadeOut(num),
            run_time=0.55,
        )
        fin = Text("Steps delay; deltas inject; both package forcing", font_size=26).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
