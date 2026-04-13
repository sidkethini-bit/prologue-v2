from manim import *


class SlopeInterceptFormScene(Scene):
    D = [5.786, 6.194, 5.858, 6.146, 5.666, 5.858, 6.146, 5.762, 5.81, 6.026]

    def construct(self):
        d = self.D

        eq = MathTex(r"y = mx + b", font_size=44, color=YELLOW).to_edge(UP)
        self.play(Write(eq), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(eq.animate.scale(0.65).to_edge(UP), run_time=0.55)
        axes = Axes(
            x_range=[-0.5, 4.5, 1],
            y_range=[-0.5, 5.5, 1],
            x_length=6,
            y_length=6,
            axis_config={"include_tip": True, "font_size": 22},
        ).shift(DOWN * 0.35)
        self.play(Create(axes), run_time=1.0)
        self.wait(d[1] - 0.55 - 1.0)

        b_dot = Dot(axes.c2p(0, 1.2), color=ORANGE, radius=0.12)
        b_lbl = Text("b", font_size=30, color=ORANGE).next_to(b_dot, LEFT, buff=0.12)
        self.play(FadeIn(b_dot), Write(b_lbl), run_time=0.65)
        self.wait(d[2] - 0.65)

        line1 = Line(axes.c2p(0, 1.2), axes.c2p(4, 3.4), color=YELLOW, stroke_width=4)
        self.play(Create(line1), run_time=0.65)
        line2 = Line(axes.c2p(0, 3.0), axes.c2p(4, 5.2), color=YELLOW, stroke_width=4)
        self.play(Transform(line1, line2), b_dot.animate.move_to(axes.c2p(0, 3.0)), run_time=0.85)
        self.play(b_lbl.animate.next_to(b_dot, LEFT, buff=0.12), run_time=0.5)
        self.wait(d[3] - 0.65 - 0.85 - 0.5)

        self.play(Indicate(eq[0][4], color=GREEN, scale_factor=1.15), run_time=0.65)
        slope_txt = Text("slope m = rise / run", font_size=24).to_edge(DOWN)
        self.play(FadeIn(slope_txt), run_time=0.55)
        self.wait(d[4] - 0.65 - 0.55)

        self.play(FadeOut(slope_txt), run_time=0.45)
        line_steep = Line(axes.c2p(0, 3.0), axes.c2p(4, 5.4), color=YELLOW, stroke_width=4)
        self.play(Transform(line1, line_steep), run_time=0.85)
        self.wait(d[5] - 0.45 - 0.85)

        line_down = Line(axes.c2p(0, 3.0), axes.c2p(4, 1.0), color=YELLOW, stroke_width=4)
        self.play(Transform(line1, line_down), run_time=0.85)
        self.wait(d[6] - 0.85)

        self.play(Indicate(b_dot, color=ORANGE, scale_factor=1.25), run_time=0.65)
        line_piv = Line(axes.c2p(0, 3.0), axes.c2p(4, 4.6), color=YELLOW, stroke_width=4)
        self.play(Transform(line1, line_piv), run_time=0.8)
        self.wait(d[7] - 0.65 - 0.8)

        self.play(FadeOut(line1), run_time=0.5)
        recap = Text("Sketch from m and b", font_size=28, color=TEAL).move_to(UP * 0.2)
        self.play(Write(recap), run_time=0.6)
        self.wait(d[8] - 0.5 - 0.6)

        self.play(FadeOut(recap), run_time=0.45)
        meta = Text("Start height b, step with slope m", font_size=26, color=GOLD).move_to(UP * 0.15)
        self.play(Write(meta), run_time=0.65)
        self.wait(d[9] - 0.45 - 0.65 - 0.55 - 0.5)

        self.play(FadeOut(meta), FadeOut(eq), FadeOut(axes), FadeOut(b_dot), FadeOut(b_lbl), run_time=0.55)
        self.wait(0.5)
