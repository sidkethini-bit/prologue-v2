from manim import *


class InterestCompareScene(Scene):
    D = [7.08, 9.02, 8.47, 6.84, 7.36, 8.56, 7.63, 8.04, 6.36, 9.52]

    def construct(self):
        d = self.D

        head = Text("Interest over time", font_size=36, color=BLUE)
        self.play(Write(head), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(FadeOut(head), run_time=0.5)
        simp = Text("Simple: same add each period → linear", font_size=28)
        self.play(Write(simp), run_time=0.75)
        self.wait(d[1] - 0.75 - 0.5)

        self.play(FadeOut(simp), run_time=0.5)
        comp = Text("Compound: interest on interest → faster growth", font_size=26)
        self.play(Write(comp), run_time=0.75)
        self.wait(d[2] - 0.75 - 0.5)

        self.play(FadeOut(comp), run_time=0.5)
        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 3, 1],
            x_length=6,
            y_length=4,
            axis_config={"include_tip": True, "font_size": 24},
        ).shift(DOWN * 0.3)
        xl = Text("time", font_size=22).next_to(axes.x_axis, DOWN)
        yl = Text("balance", font_size=22).next_to(axes.y_axis, LEFT).rotate(PI / 2)
        self.play(Create(axes), FadeIn(xl), FadeIn(yl), run_time=0.85)
        self.wait(d[3] - 0.85 - 0.5)

        lin = axes.plot(lambda t: 1 + 0.35 * t, x_range=[0, 5], color=BLUE)
        leg1 = Text("simple", font_size=22, color=BLUE).to_corner(UL).shift(DOWN * 0.8 + RIGHT * 0.3)
        self.play(Create(lin), FadeIn(leg1), run_time=0.85)
        self.wait(d[4] - 0.85)

        cur = axes.plot(lambda t: 1 * (1.18**t), x_range=[0, 5], color=RED)
        leg2 = Text("compound", font_size=22, color=RED).next_to(leg1, DOWN, aligned_edge=LEFT)
        self.play(Create(cur), FadeIn(leg2), run_time=0.85)
        self.wait(d[5] - 0.85)

        zoom = Text("Start: close together", font_size=26).to_edge(UP)
        self.play(Write(zoom), run_time=0.55)
        self.wait(d[6] - 0.55)

        self.play(FadeOut(zoom), run_time=0.5)
        pull = Text("Later: compound pulls ahead", font_size=26, color=YELLOW)
        self.play(Write(pull), run_time=0.6)
        self.wait(d[7] - 0.6 - 0.5)

        self.play(FadeOut(pull), run_time=0.5)
        gap = Text("Gap = extra from reinvestment", font_size=26).to_edge(DOWN)
        self.play(Write(gap), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(gap), run_time=0.5)
        end = Text("Same start — different ending balance", font_size=26, color=GREEN)
        self.play(Write(end), run_time=0.7)
        self.wait(d[9] - 0.7 - 0.5 - 0.55 - 0.5)

        self.play(
            FadeOut(end), FadeOut(leg2), FadeOut(leg1), FadeOut(cur), FadeOut(lin),
            FadeOut(xl), FadeOut(yl), FadeOut(axes), run_time=0.55,
        )
        self.wait(0.5)
