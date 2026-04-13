from manim import *


class FourQuadrants207Scene(Scene):
    D = [6.24, 6.31, 5.71, 6.00, 5.79, 6.05, 5.35, 5.88, 6.03, 6.15]

    def construct(self):
        d = self.D

        head = Text("The coordinate plane", font_size=40, weight=BOLD).to_edge(UP)
        self.play(Write(head), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(head.animate.scale(0.68).to_edge(UP), run_time=0.5)
        ax = Axes(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            x_length=6.5,
            y_length=6.5,
            axis_config={"include_tip": True, "font_size": 20},
        ).shift(DOWN * 0.25)
        self.play(Create(ax), run_time=0.65)
        otxt = MathTex(r"(0,0)", font_size=28, color=YELLOW).next_to(ax.c2p(0, 0), DL, buff=0.12)
        self.play(FadeIn(otxt), run_time=0.5)
        self.wait(d[1] - 0.65 - 0.5 - 0.5)

        self.play(FadeOut(otxt), run_time=0.5)
        q1 = Text("Q1: (+, +)", font_size=26, color=GREEN).move_to(ax.c2p(2.2, 2.2))
        self.play(FadeIn(q1), run_time=0.5)
        self.wait(d[2] - 0.5 - 0.5)

        self.play(FadeOut(q1), run_time=0.5)
        q2 = Text("Q2: (-, +)", font_size=26, color=BLUE).move_to(ax.c2p(-2.2, 2.2))
        self.play(FadeIn(q2), run_time=0.5)
        self.wait(d[3] - 0.5 - 0.5)

        self.play(FadeOut(q2), run_time=0.5)
        q3 = Text("Q3: (-, -)", font_size=26, color=RED).move_to(ax.c2p(-2.2, -2.2))
        self.play(FadeIn(q3), run_time=0.5)
        self.wait(d[4] - 0.5 - 0.5)

        self.play(FadeOut(q3), run_time=0.5)
        q4 = Text("Q4: (+, -)", font_size=26, color=ORANGE).move_to(ax.c2p(2.2, -2.2))
        self.play(FadeIn(q4), run_time=0.5)
        self.wait(d[5] - 0.5 - 0.5)

        self.play(FadeOut(q4), run_time=0.5)
        pts = [(2, 1), (-1, 2), (-2, -2), (1, -2)]
        dots = VGroup(*[Dot(ax.c2p(x, y), color=YELLOW, radius=0.09) for x, y in pts])
        self.play(*[FadeIn(dt) for dt in dots], run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        poly = Polygon(
            *[ax.c2p(x, y) for x, y in pts],
            color=PURPLE,
            stroke_width=4,
            fill_opacity=0.15,
        )
        self.play(Create(poly), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(Indicate(poly, scale_factor=1.02), run_time=0.5)
        note = Text("Each corner lives in its quadrant", font_size=26).to_edge(DOWN)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(d[8] - 0.5 - 0.5 - 0.5)

        self.play(FadeOut(note), run_time=0.5)
        fin = Text("One ordered pair, one point on the plane", font_size=28, color=GOLD).to_edge(DOWN)
        self.play(FadeIn(fin), run_time=0.5)
        self.wait(d[9] - 0.5 - 0.5)

        self.play(
            FadeOut(fin),
            FadeOut(poly),
            FadeOut(dots),
            FadeOut(ax),
            FadeOut(head),
            run_time=0.5,
        )
        self.wait(0.5)
