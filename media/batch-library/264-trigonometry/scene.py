from manim import *
import numpy as np


class TrigEquationGraphScene(Scene):
    D = [8.62, 6.22, 4.95, 5.85, 8.25, 8.32, 7.88, 8.47, 8.17, 5.7]

    def construct(self):
        d = self.D
        ax = Axes(
            x_range=[-2 * PI - 0.3, 2 * PI + 0.3, PI / 2],
            y_range=[-1.35, 1.35, 0.5],
            x_length=11,
            y_length=3.8,
            axis_config={"include_tip": False, "stroke_width": 2},
        ).shift(DOWN * 0.2)

        title = Text("Solve sin(x) = 1/2 graphically", font_size=34, color=BLUE).to_edge(UP)
        self.play(Write(title), run_time=0.5)
        self.wait(d[0] - 0.5)

        self.play(title.animate.scale(0.58).to_edge(UP), run_time=0.5)
        self.play(Create(ax), run_time=0.5)
        self.wait(d[1] - 1.0)

        wave = ax.plot(lambda x: np.sin(x), color=YELLOW, stroke_width=3)
        self.play(Create(wave), run_time=0.5)
        self.wait(d[2] - 0.5)

        y0 = 0.5
        xL, xR = ax.x_range[0], ax.x_range[1]
        hline = Line(ax.c2p(xL, y0), ax.c2p(xR, y0), color=RED, stroke_width=3)
        ylab = MathTex(r"y=\tfrac{1}{2}", font_size=30, color=RED).next_to(hline, RIGHT, buff=0.15).shift(UP * 0.35)
        self.play(Create(hline), FadeIn(ylab), run_time=0.5)
        self.wait(d[3] - 0.5)

        xs = [PI / 6, 5 * PI / 6, PI / 6 - 2 * PI, 5 * PI / 6 - 2 * PI, PI / 6 + 2 * PI, 5 * PI / 6 + 2 * PI]
        dots = VGroup(*[Dot(ax.c2p(x, y0), color=ORANGE, radius=0.09) for x in xs if -2 * PI - 0.2 <= x <= 2 * PI + 0.2])
        self.play(FadeIn(dots), run_time=0.5)
        self.wait(d[4] - 0.5)

        cap = Text("Two crossings per period (here)", font_size=26).to_edge(DOWN)
        self.play(FadeIn(cap), run_time=0.5)
        self.wait(d[5] - 0.5)

        self.play(FadeOut(cap), run_time=0.5)
        ext = Text("Add 2\u03c0k to reference solutions", font_size=26).to_edge(DOWN)
        self.play(FadeIn(ext), run_time=0.5)
        self.wait(d[6] - 0.5)

        self.play(FadeOut(ext), run_time=0.5)
        shift = Text("Moving the horizontal line changes how many intersections appear", font_size=24).to_edge(DOWN)
        self.play(FadeIn(shift), run_time=0.5)
        self.wait(d[7] - 0.5)

        self.play(FadeOut(shift), run_time=0.5)
        band = Text("No crossings if the line lies outside [-1,1]", font_size=26).to_edge(DOWN)
        self.play(FadeIn(band), run_time=0.5)
        self.wait(d[8] - 0.5)

        self.play(FadeOut(band), run_time=0.5)
        fin = Text("Intersections are the solution set on the graph", font_size=26, color=GREEN).to_edge(DOWN)
        self.play(FadeIn(fin), run_time=0.5)
        self.wait(d[9] - 2.0)

        self.play(FadeOut(title), FadeOut(ax), FadeOut(wave), FadeOut(hline), FadeOut(ylab), FadeOut(dots), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
