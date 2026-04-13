from manim import *


class PointSlopeFormScene(Scene):
    D = [5.57, 6.05, 5.762, 5.45, 5.786, 5.906, 5.954, 6.098, 6.146, 6.506]

    def construct(self):
        d = self.D

        axes = Axes(
            x_range=[-0.5, 5.5, 1],
            y_range=[-0.5, 5.5, 1],
            x_length=6.2,
            y_length=6,
            axis_config={"include_tip": True, "font_size": 22},
        ).shift(DOWN * 0.25)
        title = Text("Point–slope form", font_size=32, color=BLUE).to_edge(UP)
        self.play(Write(title), Create(axes), run_time=0.9)
        self.wait(d[0] - 0.9)

        self.play(title.animate.scale(0.75).to_edge(UP), run_time=0.55)
        ps = MathTex(r"y - y_1 = m(x - x_1)", font_size=36, color=YELLOW).next_to(title, DOWN, buff=0.15)
        self.play(Write(ps), run_time=0.85)
        self.wait(d[1] - 0.55 - 0.85)

        p1 = np.array([1.2, 2.0, 0])
        anchor = Dot(axes.c2p(*p1[:2]), color=RED, radius=0.14)
        ptxt = MathTex(r"(x_1,y_1)", font_size=30, color=RED).next_to(anchor, UR, buff=0.08)
        self.play(FadeIn(anchor), Write(ptxt), run_time=0.75)
        self.wait(d[2] - 0.75)

        line_a = Line(axes.c2p(0.2, 0.8), axes.c2p(5, 4.2), color=GREEN, stroke_width=4)
        self.play(Create(line_a), run_time=0.65)
        self.wait(d[3] - 0.65)

        line_b = Line(axes.c2p(0.2, 1.5), axes.c2p(5, 5.0), color=GREEN, stroke_width=4)
        self.play(Transform(line_a, line_b), run_time=0.85)
        self.wait(d[4] - 0.85)

        line_c = Line(axes.c2p(0.2, 2.3), axes.c2p(5, 2.8), color=GREEN, stroke_width=4)
        self.play(Transform(line_a, line_c), run_time=0.85)
        self.wait(d[5] - 0.85)

        line_d = Line(axes.c2p(0.2, 1.0), axes.c2p(5, 2.0), color=GREEN, stroke_width=4)
        self.play(Transform(line_a, line_d), run_time=0.85)
        self.wait(d[6] - 0.85)

        line_e = Line(axes.c2p(0.2, 3.5), axes.c2p(5, 1.0), color=GREEN, stroke_width=4)
        self.play(Transform(line_a, line_e), run_time=0.85)
        self.wait(d[7] - 0.85)

        note = Text("Any non-vertical line: some anchor + m", font_size=22).to_edge(DOWN)
        self.play(FadeIn(note), run_time=0.6)
        self.wait(d[8] - 0.6)

        self.play(FadeOut(note), run_time=0.45)
        vec = Text("Point + direction → line", font_size=26, color=TEAL).to_edge(DOWN)
        self.play(Write(vec), run_time=0.6)
        self.wait(d[9] - 0.45 - 0.6 - 0.55 - 0.5)

        self.play(
            FadeOut(vec),
            FadeOut(line_a),
            FadeOut(anchor),
            FadeOut(ptxt),
            FadeOut(ps),
            FadeOut(title),
            FadeOut(axes),
            run_time=0.55,
        )
        self.wait(0.5)
