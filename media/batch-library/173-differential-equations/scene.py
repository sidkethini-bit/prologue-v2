from manim import *
import numpy as np

class SlopeFieldFlowScene(Scene):
    D = [9.48, 9.41, 11.19, 9.60, 9.07, 10.18, 9.22, 9.67, 9.31, 8.66]
    def construct(self):
        d = self.D
        title = Text("Slope field", font_size=40, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        self.wait(d[0] - 0.55)

        row1 = Text("Arrows match dy/dx at sample points", font_size=26).shift(UP * 2.1)
        self.play(FadeIn(row1), run_time=0.55)
        self.wait(d[1] - 0.55)

        self.play(FadeOut(row1), run_time=0.5)
        de = MathTex(r"\frac{dy}{dx} = -0.7y", font_size=38).next_to(title, DOWN, buff=0.22)
        self.play(Write(de), run_time=0.55)
        self.wait(d[2] - 0.55)

        ax = Axes(
            x_range=[-2.2, 2.2, 1],
            y_range=[-1.5, 1.5, 1],
            x_length=8.5,
            y_length=4.0,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.35)

        def slope(x, y):
            return -0.7 * y

        ars = VGroup()
        for xi in np.linspace(-2.0, 2.0, 13):
            for yi in np.linspace(-1.25, 1.25, 9):
                m = slope(xi, yi)
                n = np.sqrt(1 + m * m)
                hx = 0.11 / n
                hy = m * hx
                p0 = ax.c2p(xi - hx / 2, yi - hy / 2)
                p1 = ax.c2p(xi + hx / 2, yi + hy / 2)
                ars.add(
                    Arrow(
                        p0,
                        p1,
                        buff=0,
                        stroke_width=1.4,
                        max_tip_length_to_length_ratio=0.22,
                        color=GRAY_B,
                    )
                )

        self.play(Create(ax), run_time=0.6)
        self.play(Create(ars), run_time=0.95)
        self.wait(d[3] - 0.6 - 0.95)

        note = Text("Solutions thread the arrows", font_size=26, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(note), run_time=0.55)
        self.wait(d[4] - 0.55)

        self.play(FadeOut(note), run_time=0.5)

        def sol(x, C):
            return C * np.exp(-0.7 * x)

        c1 = ax.plot(lambda x: sol(x, 1.15), x_range=[-2.0, 2.0], color=BLUE, stroke_width=3.5)
        self.play(Create(c1), run_time=0.65)
        self.wait(d[5] - 0.65)

        c2 = ax.plot(lambda x: sol(x, -0.75), x_range=[-2.0, 2.0], color=GREEN, stroke_width=3.5)
        self.play(Create(c2), run_time=0.65)
        self.wait(d[6] - 0.65)

        self.play(Indicate(c1, scale_factor=1.02), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(Indicate(ars[:24], scale_factor=1.04), run_time=0.6)
        self.wait(d[8] - 0.6)

        self.play(
            FadeOut(title),
            FadeOut(de),
            FadeOut(ax),
            FadeOut(ars),
            FadeOut(c1),
            FadeOut(c2),
            run_time=0.55,
        )
        fin = Text("Slope field + integral curves visualize the ODE", font_size=28).shift(UP * 0.15)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
