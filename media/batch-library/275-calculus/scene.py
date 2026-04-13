from manim import *


class PolarSectorAreaScene(Scene):
    D = [6.75, 7.30, 8.45, 8.09, 7.63, 6.94, 8.19, 7.54, 8.19, 7.75]

    def construct(self):
        d = self.D
        title = Text("Polar area: sector sweep", font_size=40, color=GOLD)
        self.play(Write(title), run_time=0.6)
        self.wait(d[0] - 0.6)

        self.play(title.animate.scale(0.48).to_edge(UP), run_time=0.5)
        O = ORIGIN + LEFT * 2.2 + DOWN * 0.2
        axes = Axes(
            x_range=[-0.5, 4.0, 1],
            y_range=[-0.5, 3.5, 1],
            x_length=5.5,
            y_length=4.0,
            axis_config={"include_tip": True},
        ).shift(O)
        self.play(Create(axes), run_time=0.7)
        pol = MathTex(r"(r,\theta)", font_size=34).to_edge(DOWN)
        self.play(Write(pol), run_time=0.6)
        self.wait(d[1] - 0.5 - 0.7 - 0.6)

        self.play(FadeOut(pol), run_time=0.5)
        curve = ParametricFunction(
            lambda t: axes.c2p((1.2 + 0.55 * np.cos(3 * t)) * np.cos(t), (1.2 + 0.55 * np.cos(3 * t)) * np.sin(t)),
            t_range=[0.15, 2.1],
            color=BLUE,
        )
        self.play(Create(curve), run_time=0.85)
        self.wait(d[2] - 0.5 - 0.85)

        a0 = axes.c2p(0, 0)
        p1 = axes.c2p(1.5 * np.cos(0.35), 1.5 * np.sin(0.35))
        p2 = axes.c2p(1.55 * np.cos(0.95), 1.55 * np.sin(0.95))
        sector = Polygon(a0, p1, p2, color=YELLOW, fill_opacity=0.4, stroke_width=2)
        self.play(FadeIn(sector), run_time=0.65)
        self.wait(d[3] - 0.5 - 0.65)

        self.play(FadeOut(sector), run_time=0.5)
        wedge = MathTex(r"dA \approx \tfrac{1}{2} r^2\,d\theta", font_size=32).to_edge(DOWN)
        self.play(Write(wedge), run_time=0.75)
        self.wait(d[4] - 0.5 - 0.75)

        self.play(FadeOut(wedge), run_time=0.5)
        s2 = Polygon(
            a0,
            axes.c2p(1.45 * np.cos(0.25), 1.45 * np.sin(0.25)),
            axes.c2p(1.48 * np.cos(0.55), 1.48 * np.sin(0.55)),
            color=GREEN,
            fill_opacity=0.35,
        )
        s3 = Polygon(
            a0,
            axes.c2p(1.4 * np.cos(0.9), 1.4 * np.sin(0.9)),
            axes.c2p(1.42 * np.cos(1.15), 1.42 * np.sin(1.15)),
            color=GREEN,
            fill_opacity=0.35,
        )
        self.play(FadeIn(s2), FadeIn(s3), run_time=0.7)
        self.wait(d[5] - 0.5 - 0.7)

        self.play(FadeOut(s2), FadeOut(s3), run_time=0.5)
        integ = MathTex(r"A = \int_{\alpha}^{\beta} \tfrac{1}{2} r(\theta)^2\,d\theta", font_size=30).to_edge(DOWN)
        self.play(Write(integ), run_time=0.85)
        self.wait(d[6] - 0.5 - 0.85)

        self.play(FadeOut(integ), run_time=0.5)
        note = Text("R grows → wider wedges; more angle → more wedges", font_size=24).to_edge(DOWN)
        self.play(FadeIn(note), run_time=0.65)
        self.wait(d[7] - 0.5 - 0.65)

        self.play(FadeOut(note), run_time=0.5)
        alt = Text("Sectors from the pole, not vertical dx strips", font_size=28, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(alt), run_time=0.6)
        self.wait(d[8] - 0.5 - 0.6)

        self.play(FadeOut(alt), run_time=0.5)
        recap = MathTex(r"\text{Area} = \lim \sum \tfrac{1}{2}r^2\Delta\theta", font_size=28).next_to(axes, DOWN, buff=0.2)
        self.play(Write(recap), run_time=0.8)
        self.wait(d[9] - 0.5 - 0.8)

        self.play(FadeOut(title), FadeOut(axes), FadeOut(curve), FadeOut(recap), run_time=0.5)
        self.wait(0.5)
