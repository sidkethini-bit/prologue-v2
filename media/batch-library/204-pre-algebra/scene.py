from manim import *


class ProportionalLine204Scene(Scene):
    D = [5.88, 5.64, 5.07, 6.31, 5.83, 5.74, 5.74, 5.67, 6.17, 6.31]

    def construct(self):
        d = self.D

        t = Text("Proportional relationships", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(t), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t.animate.scale(0.72).to_edge(UP), run_time=0.5)
        ax = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 10, 2],
            x_length=5.0,
            y_length=4.0,
            axis_config={"include_tip": True, "font_size": 22},
        ).shift(DOWN * 0.35)
        xl = Text("cups", font_size=24).next_to(ax.x_axis, DOWN, buff=0.25)
        yl = Text("dollars", font_size=24).next_to(ax.y_axis, LEFT, buff=0.15).rotate(PI / 2)
        self.play(Create(ax), run_time=0.65)
        self.play(FadeIn(xl), run_time=0.5)
        self.wait(d[1] - 0.65 - 0.5 - 0.5)

        self.play(FadeIn(yl), run_time=0.5)
        self.wait(d[2] - 0.5 - 0.5)

        ori = Dot(ax.c2p(0, 0), color=YELLOW, radius=0.09)
        self.play(FadeIn(ori), run_time=0.5)
        self.play(Indicate(ori, scale_factor=1.4), run_time=0.5)
        oz = Text("Zero cups, zero dollars", font_size=26).next_to(ax, UP, buff=0.15)
        self.play(FadeIn(oz), run_time=0.5)
        self.wait(d[3] - 0.5 - 0.5 - 0.5 - 0.65)

        self.play(FadeOut(oz), run_time=0.5)
        p1 = Dot(ax.c2p(2, 4), color=GREEN, radius=0.09)
        self.play(FadeIn(p1), run_time=0.5)
        self.wait(d[4] - 0.5 - 0.5)

        p2 = Dot(ax.c2p(4, 8), color=GREEN, radius=0.09)
        self.play(FadeIn(p2), run_time=0.5)
        self.wait(d[5] - 0.5 - 0.5)

        line = Line(ax.c2p(0, 0), ax.c2p(4.5, 9), color=BLUE, stroke_width=4)
        self.play(Create(line), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(Indicate(line, scale_factor=1.02), run_time=0.5)
        dub = Text("Double cups, double dollars", font_size=28).to_edge(DOWN)
        self.play(FadeIn(dub), run_time=0.5)
        self.wait(d[7] - 0.5 - 0.5 - 0.5)

        self.play(FadeOut(dub), run_time=0.5)
        slope = MathTex(r"k = \frac{\text{dollars}}{\text{cups}}", font_size=30).to_edge(DOWN)
        self.play(Write(slope), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5 - 0.5)

        self.play(FadeOut(slope), run_time=0.5)
        warn = Text("No origin crossing means a hidden flat fee", font_size=26, color=RED)
        warn.to_edge(DOWN)
        self.play(FadeIn(warn), run_time=0.5)
        self.wait(d[9] - 0.5 - 0.5)

        self.play(
            FadeOut(warn),
            FadeOut(line),
            FadeOut(p2),
            FadeOut(p1),
            FadeOut(ori),
            FadeOut(yl),
            FadeOut(xl),
            FadeOut(ax),
            FadeOut(t),
            run_time=0.5,
        )
        self.wait(0.5)
