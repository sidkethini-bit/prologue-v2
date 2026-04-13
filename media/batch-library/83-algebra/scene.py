from manim import *


class DomainRangeProjectionScene(Scene):
    D = [7.66, 6.41, 7.87, 7.61, 6.19, 7.80, 7.92, 8.50, 7.71, 6.67]

    def construct(self):
        d = self.D
        title = Text("Domain and range from projections", font_size=32, color=BLUE)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(FadeOut(title), run_time=0.5)
        ax = Axes(
            x_range=[-0.5, 4, 1],
            y_range=[-0.5, 3.5, 1],
            x_length=7,
            y_length=4.2,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.25)
        curve = ax.plot(lambda x: 0.2 * (x - 2) ** 2 + 0.5, x_range=[0.5, 3.5], color=YELLOW)
        self.play(Create(ax), Create(curve), run_time=1.5)
        self.wait(d[1] - 2.0)

        dx = Line(ax.c2p(0.5, 0), ax.c2p(3.5, 0), stroke_width=10, color=BLUE, stroke_opacity=0.45)
        self.play(Create(dx), run_time=0.75)
        self.wait(d[2] - 0.75)

        dom = MathTex(r"\text{domain}", font_size=30, color=BLUE).next_to(dx, DOWN, buff=0.25)
        self.play(FadeIn(dom), run_time=0.65)
        self.wait(d[3] - 0.65)

        ylo = 0.2 * (0.5 - 2) ** 2 + 0.5
        yhi = 0.2 * (3.5 - 2) ** 2 + 0.5
        dy = Line(ax.c2p(0, ylo), ax.c2p(0, yhi), stroke_width=10, color=GREEN, stroke_opacity=0.45)
        self.play(Create(dy), run_time=0.75)
        self.wait(d[4] - 0.75)

        rng = MathTex(r"\text{range}", font_size=30, color=GREEN).next_to(dy, LEFT, buff=0.25)
        self.play(FadeIn(rng), run_time=0.65)
        self.wait(d[5] - 0.65)

        vtest = DashedLine(ax.c2p(2.5, -0.5), ax.c2p(2.5, 3.5), color=GRAY)
        self.play(Create(vtest), run_time=0.65)
        self.wait(d[6] - 0.65)

        self.play(Indicate(curve, scale_factor=1.02), run_time=0.75)
        self.wait(d[7] - 0.75)

        self.play(FadeOut(vtest), run_time=0.5)
        dots = VGroup(
            Dot(ax.c2p(0.5, ylo), radius=0.07, color=YELLOW),
            Dot(ax.c2p(3.5, yhi), radius=0.07, color=YELLOW),
        )
        self.play(FadeIn(dots), run_time=0.65)
        self.wait(d[8] - 1.15)

        self.play(FadeOut(dots), run_time=0.5)
        sumup = Text("Shadows on the axes tell the story", font_size=28).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(sumup), run_time=0.75)
        self.wait(d[9] - 1.25)

        self.play(
            FadeOut(sumup),
            FadeOut(rng),
            FadeOut(dy),
            FadeOut(dom),
            FadeOut(dx),
            FadeOut(curve),
            FadeOut(ax),
            run_time=0.5,
        )
        self.wait(0.5)
