from manim import *


class SlopeStaircaseScene(Scene):
    D = [6.722, 7.298, 8.042, 6.770, 6.818, 6.146, 5.570, 6.866, 6.530, 6.722]

    def construct(self):
        d = self.D
        title = Text("Slope: rise over run", font_size=40, color=GOLD)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.5).to_edge(UP), run_time=0.6)
        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 7, 1],
            x_length=6,
            y_length=4.2,
            axis_config={"include_tip": True, "font_size": 22},
        ).shift(DOWN * 0.35)
        self.play(Create(axes), run_time=1.0)
        p1 = axes.c2p(1, 1)
        p2 = axes.c2p(4, 5)
        d1 = Dot(p1, color=BLUE, radius=0.1)
        d2 = Dot(p2, color=BLUE, radius=0.1)
        self.play(FadeIn(d1), FadeIn(d2), run_time=0.65)
        self.wait(d[1] - 0.6 - 1.0 - 0.65)

        a1 = axes.c2p(1, 1)
        a2 = axes.c2p(3, 1)
        a3 = axes.c2p(3, 3)
        a4 = axes.c2p(4, 3)
        a5 = axes.c2p(4, 5)
        stair = VGroup(
            Line(a1, a2, color=YELLOW),
            Line(a2, a3, color=YELLOW),
            Line(a3, a4, color=YELLOW),
            Line(a4, a5, color=YELLOW),
        )
        self.play(Create(stair), run_time=1.2)
        self.wait(d[2] - 1.2)

        self.play(
            Indicate(stair[0], color=GREEN, scale_factor=1.08),
            Indicate(stair[2], color=GREEN, scale_factor=1.08),
            run_time=1.0,
        )
        run_lbl = Text("run (horizontal steps)", font_size=28, color=GREEN).to_edge(DOWN)
        self.play(FadeIn(run_lbl), run_time=0.6)
        self.wait(d[3] - 1.0 - 0.6)

        self.play(FadeOut(run_lbl), run_time=0.5)
        self.play(
            Indicate(stair[1], color=RED, scale_factor=1.08),
            Indicate(stair[3], color=RED, scale_factor=1.08),
            run_time=1.0,
        )
        rise_lbl = Text("rise (vertical steps)", font_size=28, color=RED).to_edge(DOWN)
        self.play(FadeIn(rise_lbl), run_time=0.6)
        self.wait(d[4] - 0.5 - 1.0 - 0.6)

        self.play(FadeOut(rise_lbl), run_time=0.5)
        rise_note = MathTex(r"\text{rise} = 2 + 2 = 4", font_size=36, color=RED).to_edge(DOWN)
        self.play(Write(rise_note), run_time=0.85)
        self.wait(d[5] - 0.5 - 0.85)

        self.play(FadeOut(rise_note), run_time=0.5)
        run_note = MathTex(r"\text{run} = 2 + 1 = 3", font_size=36, color=GREEN).to_edge(DOWN)
        self.play(Write(run_note), run_time=0.85)
        self.wait(d[6] - 0.5 - 0.85)

        self.play(FadeOut(run_note), run_time=0.5)
        slope = MathTex(r"m = \frac{\text{rise}}{\text{run}} = \frac{4}{3}", font_size=40, color=YELLOW)
        slope.next_to(axes, UP, buff=0.2)
        self.play(Write(slope), run_time=1.0)
        self.wait(d[7] - 0.5 - 1.0)

        steep = Text("Steeper stairs → bigger rise for the same run", font_size=28, color=ORANGE).to_edge(DOWN)
        self.play(FadeIn(steep), run_time=0.85)
        self.wait(d[8] - 0.85)

        self.play(FadeOut(steep), run_time=0.5)
        recap = Text("Slope = rise over run along the staircase", font_size=30, color=TEAL).to_edge(DOWN)
        self.play(Write(recap), run_time=0.85)
        self.wait(d[9] - 0.5 - 0.85)

        self.play(
            FadeOut(recap),
            FadeOut(slope),
            FadeOut(stair),
            FadeOut(d1),
            FadeOut(d2),
            FadeOut(axes),
            FadeOut(title),
            run_time=0.5,
        )
        self.wait(0.5)
