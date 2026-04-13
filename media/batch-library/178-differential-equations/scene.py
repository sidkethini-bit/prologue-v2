from manim import *
import numpy as np

class SuperpositionODEScene(Scene):
    D = [10.13, 9.41, 9.05, 8.76, 9.77, 9.22, 9.15, 8.09, 9.10, 7.51]
    def construct(self):
        d = self.D
        title = Text("Superposition for linear ODEs", font_size=34, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        self.wait(d[0] - 0.55)

        lin = MathTex(r"L[y]=f", font_size=38).shift(UP * 1.0)
        self.play(Write(lin), run_time=0.55)
        self.wait(d[1] - 0.55)

        ax = Axes(
            x_range=[0, TAU + 0.2, PI / 2],
            y_range=[-2.5, 2.5, 1],
            x_length=8.0,
            y_length=3.8,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.45)

        y1 = ax.plot(lambda x: 0.9 * np.sin(x), x_range=[0, TAU], color=BLUE, stroke_width=2.8)
        y2 = ax.plot(lambda x: 0.45 * np.sin(2 * x), x_range=[0, TAU], color=GREEN, stroke_width=2.8)
        ys = ax.plot(lambda x: 0.9 * np.sin(x) + 0.45 * np.sin(2 * x), x_range=[0, TAU], color=GOLD, stroke_width=3.4)

        self.play(FadeOut(lin), run_time=0.5)
        self.play(Create(ax), run_time=0.55)
        self.play(Create(y1), run_time=0.6)
        self.wait(d[2] - 0.5 - 0.55 - 0.6)

        self.play(Create(y2), run_time=0.6)
        self.wait(d[3] - 0.6)

        self.play(Create(ys), run_time=0.65)
        self.wait(d[4] - 0.65)

        hom = Text("Homogeneous solutions still add with their own constants", font_size=22).to_edge(DOWN)
        self.play(FadeIn(hom), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(hom), run_time=0.5)
        four = Text("Fourier and Laplace exploit the same linearity", font_size=24).shift(DOWN * 2.35)
        self.play(FadeIn(four), run_time=0.55)
        self.wait(d[6] - 0.55)

        self.play(FadeOut(four), run_time=0.5)
        nl = Text("Nonlinear equations break naive adding", font_size=26, color=RED).to_edge(DOWN)
        self.play(FadeIn(nl), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(nl), run_time=0.5)
        self.play(Indicate(ys, scale_factor=1.02), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(FadeOut(title), FadeOut(ax), FadeOut(y1), FadeOut(y2), FadeOut(ys), run_time=0.55)
        fin = Text("Particular solutions add when forcing adds", font_size=28).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
