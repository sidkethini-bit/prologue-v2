from manim import *
import numpy as np

class EulerSlopeFieldScene(Scene):
    D = [8.71, 10.51, 9.82, 9.72, 9.03, 8.67, 9.48, 8.81, 9.46, 8.02]
    def construct(self):
        d = self.D
        t0 = Text("Euler's method on a slope field", font_size=34, color=GOLD).to_edge(UP)
        self.play(Write(t0), run_time=0.55)
        self.wait(d[0] - 0.55)

        t1 = Text("Each step uses local slope, then marches in x", font_size=26).shift(UP * 2.05)
        self.play(FadeIn(t1), run_time=0.55)
        self.wait(d[1] - 0.55)

        self.play(FadeOut(t1), run_time=0.5)
        eq = MathTex(r"\frac{dy}{dx} = -y", font_size=38).next_to(t0, DOWN, buff=0.2)
        self.play(Write(eq), run_time=0.55)
        self.wait(d[2] - 0.55)

        ax = Axes(
            x_range=[-0.2, 2.4, 0.5],
            y_range=[-0.2, 1.35, 0.25],
            x_length=8.0,
            y_length=4.2,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.25)

        def slope(x, y):
            return -y

        ars = VGroup()
        for xi in np.linspace(0.1, 2.2, 10):
            for yi in np.linspace(0.05, 1.2, 7):
                m = slope(xi, yi)
                n = np.sqrt(1 + m * m)
                hx = 0.09 / n
                hy = m * hx
                p0 = ax.c2p(xi - hx / 2, yi - hy / 2)
                p1 = ax.c2p(xi + hx / 2, yi + hy / 2)
                ars.add(
                    Arrow(
                        p0,
                        p1,
                        buff=0,
                        stroke_width=1.2,
                        max_tip_length_to_length_ratio=0.2,
                        color=GRAY_E,
                    )
                )

        true_curve = ax.plot(lambda x: np.exp(-x), x_range=[0.0, 2.35], color=BLUE, stroke_width=2.8)

        self.play(Create(ax), run_time=0.55)
        self.play(Create(ars), run_time=0.85)
        self.wait(d[3] - 0.55 - 0.85)

        self.play(Create(true_curve), run_time=0.65)
        leg = MathTex(r"\text{Exact: } e^{-x}", font_size=28, color=BLUE).to_edge(DOWN).shift(LEFT * 2.2)
        self.play(FadeIn(leg), run_time=0.55)
        self.wait(d[4] - 0.65 - 0.55)

        h = 0.38
        xs = [0.0]
        ys = [1.0]
        x, y = 0.0, 1.0
        while x < 2.2:
            y = y + h * (-y)
            x = x + h
            xs.append(x)
            ys.append(y)

        pts = [Dot(ax.c2p(xs[i], ys[i]), radius=0.06, color=ORANGE) for i in range(len(xs))]
        segs = VGroup()
        for i in range(len(xs) - 1):
            segs.add(Line(ax.c2p(xs[i], ys[i]), ax.c2p(xs[i + 1], ys[i + 1]), color=ORANGE, stroke_width=3.5))

        self.play(FadeIn(VGroup(*pts[:1])), run_time=0.5)
        self.play(Create(segs), FadeIn(VGroup(*pts[1:])), run_time=1.1)
        self.wait(d[5] - 0.5 - 1.1)

        err_note = Text("Corners show accumulated error vs smooth truth", font_size=24, color=YELLOW).next_to(leg, RIGHT, buff=0.6)
        self.play(FadeIn(err_note), run_time=0.55)
        self.wait(d[6] - 0.55)

        self.play(FadeOut(err_note), run_time=0.5)
        sm = Text("Smaller step size hugs the dashed exponential tighter", font_size=24).shift(DOWN * 2.35)
        self.play(FadeIn(sm), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(sm), run_time=0.5)
        self.play(Indicate(segs, scale_factor=1.02), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(
            FadeOut(t0),
            FadeOut(eq),
            FadeOut(ax),
            FadeOut(ars),
            FadeOut(true_curve),
            FadeOut(leg),
            FadeOut(segs),
            FadeOut(VGroup(*pts)),
            run_time=0.55,
        )
        fin = Text("Euler trades simplicity for visible discretization error", font_size=28).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
