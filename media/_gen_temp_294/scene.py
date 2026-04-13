from manim import *
import numpy as np


class ExponentialPoissonWaitScene(Scene):
    D = [7.080, 6.552, 6.696, 7.200, 6.096, 7.272, 5.448, 7.584, 6.360, 6.624]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        lam = 1.2

        def dens(t):
            return lam * np.exp(-lam * t)

        ax = Axes(
            x_range=[0, 4.5, 1],
            y_range=[0, dens(0) * 1.15, 0.3],
            x_length=8,
            y_length=3.0,
            axis_config={"include_tip": True, "stroke_width": 2},
        ).shift(DOWN * 0.35)

        curve = ax.plot(dens, x_range=[0, 4.5], color=YELLOW, stroke_width=3)

        e = 0.0
        title = Text("Exponential gaps between Poisson events", font_size=30, color=GOLD).to_edge(UP, buff=0.2)
        self.play(Write(title), run_time=0.65)
        e += 0.65
        self.wseg(0, e)

        e = 0.0
        self.play(Create(ax), run_time=0.7)
        e += 0.7
        self.play(Create(curve), run_time=0.75)
        e += 0.75
        self.wseg(1, e)

        e = 0.0
        cap = Text("Short waits are common; long waits taper off", font_size=24, color=WHITE).to_edge(DOWN, buff=0.25)
        self.play(Write(cap), run_time=0.6)
        e += 0.6
        self.wseg(2, e)

        e = 0.0
        self.play(Indicate(curve, scale_factor=1.02), run_time=0.65)
        e += 0.65
        self.wseg(3, e)

        e = 0.0
        c2 = Text("Higher rate λ → steeper decay, quicker arrivals", font_size=24, color=TEAL).move_to(cap)
        self.play(Transform(cap, c2), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        c3 = Text("Total area under the curve equals one", font_size=24, color=BLUE).move_to(cap)
        self.play(Transform(cap, c3), run_time=0.55)
        e += 0.55
        self.play(Indicate(curve, scale_factor=1.01), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        t0, t1 = 1.0, 3.0
        xs = np.linspace(t0, t1, 24)
        pts = [ax.c2p(t0, 0)]
        for xv in xs:
            pts.append(ax.c2p(xv, dens(xv)))
        pts.append(ax.c2p(t1, 0))
        tail = Polygon(*pts, fill_opacity=0.4, color=RED, stroke_width=0)
        self.play(FadeIn(tail), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        c4 = Text("Poisson counts in windows pair with exponential gaps", font_size=24, color=YELLOW).move_to(cap)
        self.play(Transform(cap, c4), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        c5 = Text("Continuous analog of geometric waiting", font_size=24, color=GREEN).move_to(cap)
        self.play(Transform(cap, c5), run_time=0.55)
        e += 0.55
        self.play(Indicate(tail, scale_factor=1.03), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Exponential models time until the next event", font_size=26, color=GOLD).move_to(cap)
        self.play(Transform(cap, fin), run_time=0.55)
        e += 0.55
        self.play(Indicate(curve, scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(9, e)
        self.wait(0.5)
