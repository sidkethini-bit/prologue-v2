from manim import *


class ScatterPlotCorrelationScene(Scene):
    D = [9.63, 10.20, 9.75, 9.34, 9.07, 9.72, 10.06, 8.52, 8.07, 9.00]

    def construct(self):
        d = self.D

        t0 = Text("Scatter plots & correlation", font_size=38, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(max(0.01, d[0] - 0.65))

        self.play(FadeOut(t0), run_time=0.5)
        ax1 = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 5, 1],
            x_length=3.0,
            y_length=2.8,
            axis_config={"include_tip": False, "font_size": 20},
        ).shift(LEFT * 2.8 + DOWN * 0.2)
        pts1 = [ax1.c2p(1, 1.2), ax1.c2p(2, 2.0), ax1.c2p(3, 2.7), ax1.c2p(4, 3.8)]
        dg1 = VGroup(*[Dot(p, color=GREEN, radius=0.07) for p in pts1])
        ln1 = Line(ax1.c2p(0.5, 0.6), ax1.c2p(4.5, 4.2), color=GREEN, stroke_width=2)
        pos = Text("Positive: both increase", font_size=24, color=GREEN).next_to(ax1, UP, buff=0.15)
        self.play(Create(ax1), FadeIn(pos), run_time=0.65)
        self.play(FadeIn(dg1), Create(ln1), run_time=0.75)
        self.wait(max(0.01, d[1] - 0.65 - 0.75 - 0.5))

        self.play(FadeOut(pos), FadeOut(ln1), FadeOut(dg1), FadeOut(ax1), run_time=0.5)
        ax2 = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 5, 1],
            x_length=3.0,
            y_length=2.8,
            axis_config={"include_tip": False, "font_size": 20},
        ).shift(LEFT * 2.8 + DOWN * 0.2)
        pts2 = [ax2.c2p(1, 3.9), ax2.c2p(2, 3.0), ax2.c2p(3, 2.2), ax2.c2p(4, 1.1)]
        dg2 = VGroup(*[Dot(p, color=RED, radius=0.07) for p in pts2])
        ln2 = Line(ax2.c2p(0.5, 4.2), ax2.c2p(4.5, 0.7), color=RED, stroke_width=2)
        neg = Text("Negative: one up, one down", font_size=24, color=RED).next_to(ax2, UP, buff=0.15)
        self.play(Create(ax2), FadeIn(neg), run_time=0.65)
        self.play(FadeIn(dg2), Create(ln2), run_time=0.75)
        self.wait(max(0.01, d[2] - 0.65 - 0.75 - 0.5))

        self.play(FadeOut(neg), FadeOut(ln2), FadeOut(dg2), FadeOut(ax2), run_time=0.5)
        ax3 = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 5, 1],
            x_length=3.0,
            y_length=2.8,
            axis_config={"include_tip": False, "font_size": 20},
        ).shift(LEFT * 2.8 + DOWN * 0.2)
        rng = np.random.default_rng(0)
        pts3 = [ax3.c2p(float(rng.uniform(0.5, 4.5)), float(rng.uniform(0.5, 4.5))) for _ in range(12)]
        dg3 = VGroup(*[Dot(p, color=GRAY, radius=0.06) for p in pts3])
        none = Text("Little linear trend: scattered", font_size=24, color=GRAY).next_to(ax3, UP, buff=0.15)
        self.play(Create(ax3), FadeIn(none), run_time=0.65)
        self.play(FadeIn(dg3), run_time=0.75)
        self.wait(max(0.01, d[3] - 0.65 - 0.75 - 0.5))

        self.play(FadeOut(none), run_time=0.5)
        caus = Text("Trend ≠ proof of causation", font_size=28, color=YELLOW).to_edge(UP)
        self.play(FadeIn(caus), run_time=0.65)
        self.wait(max(0.01, d[4] - 0.65 - 0.5))

        self.play(FadeOut(caus), run_time=0.5)
        out = Dot(ax3.c2p(1.0, 4.6), color=ORANGE, radius=0.12)
        self.play(FadeIn(out), Indicate(out, scale_factor=1.2), run_time=0.75)
        self.wait(max(0.01, d[5] - 0.75 - 0.5))

        self.play(FadeOut(out), run_time=0.5)
        fit = Text("Imagine a best-fit line through a cloud", font_size=26, color=TEAL).to_edge(UP)
        self.play(FadeIn(fit), run_time=0.65)
        self.wait(max(0.01, d[6] - 0.65 - 0.5))

        self.play(FadeOut(fit), run_time=0.5)
        mess = Text("Real data: weak vs strong correlation", font_size=26, color=BLUE_B).to_edge(UP)
        self.play(FadeIn(mess), run_time=0.65)
        self.wait(max(0.01, d[7] - 0.65 - 0.5))

        self.play(FadeOut(mess), run_time=0.5)
        lab = Text("Label axes with units + title", font_size=28, color=GOLD).to_edge(UP)
        self.play(FadeIn(lab), run_time=0.65)
        self.wait(max(0.01, d[8] - 0.65 - 0.5))

        self.play(FadeOut(lab), run_time=0.5)
        fin = Text("Direction: up, down, or scattered", font_size=32, color=PURPLE_A)
        self.play(Write(fin), run_time=0.65)
        self.wait(max(0.01, d[9] - 0.65 - 0.5 - 0.55 - 0.5))

        self.play(
            FadeOut(fin),
            FadeOut(dg3),
            FadeOut(ax3),
            run_time=0.55,
        )
        self.wait(0.5)
