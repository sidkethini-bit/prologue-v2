from manim import *


class SurfaceRevolutionScene(Scene):
    D = [8.21, 7.15, 7.66, 8.33, 7.08, 9.41, 9.46, 7.97, 6.77, 7.44]

    def construct(self):
        d = self.D
        title = Text("Surface area of revolution", font_size=38, color=GOLD)
        self.play(Write(title), run_time=0.6)
        self.wait(d[0] - 0.6)

        self.play(title.animate.scale(0.48).to_edge(UP), run_time=0.5)
        ax = Axes(
            x_range=[0.2, 3.2, 0.5],
            y_range=[0, 2.2, 0.5],
            x_length=6.0,
            y_length=3.2,
            axis_config={"include_tip": True},
        ).shift(LEFT * 0.4 + UP * 0.1)
        g = ax.plot(lambda x: 0.35 * x * x + 0.35, x_range=[0.35, 2.85], color=BLUE)
        axis_x = ax.get_x_axis()
        self.play(Create(ax), Create(g), run_time=0.85)
        self.wait(d[1] - 0.5 - 0.85)

        self.play(Indicate(axis_x, scale_factor=1.02), run_time=0.6)
        circ = Circle(radius=0.55, color=TEAL, stroke_width=3).next_to(ax, RIGHT, buff=0.35).shift(UP * 0.4)
        self.play(Create(circ), run_time=0.65)
        self.wait(d[2] - 0.5 - 0.6 - 0.65)

        self.play(FadeOut(circ), run_time=0.5)
        p1 = ax.c2p(1.15, 0.35 * 1.15 * 1.15 + 0.35)
        p2 = ax.c2p(1.55, 0.35 * 1.55 * 1.55 + 0.35)
        ds_seg = Line(p1, p2, color=YELLOW, stroke_width=4)
        self.play(Create(ds_seg), run_time=0.55)
        self.wait(d[3] - 0.5 - 0.55)

        self.play(FadeOut(ds_seg), run_time=0.5)
        strip = Rectangle(width=2.2, height=0.35, color=GREEN, fill_opacity=0.45, stroke_width=2)
        strip.next_to(ax, RIGHT, buff=0.5).shift(DOWN * 0.15)
        lbl = MathTex(r"\approx 2\pi r\,ds", font_size=30).next_to(strip, DOWN, buff=0.15)
        self.play(FadeIn(strip), Write(lbl), run_time=0.75)
        self.wait(d[4] - 0.5 - 0.75)

        self.play(FadeOut(lbl), run_time=0.5)
        form = MathTex(r"S = \int 2\pi r\,ds", font_size=34).to_edge(DOWN)
        self.play(Write(form), run_time=0.75)
        self.wait(d[5] - 0.5 - 0.75)

        self.play(FadeOut(form), run_time=0.5)
        rot = Text("Around x-axis: r = |y|, ds = √(1+(y′)²) dx", font_size=24).to_edge(DOWN)
        self.play(FadeIn(rot), run_time=0.7)
        self.wait(d[6] - 0.5 - 0.7)

        self.play(FadeOut(rot), run_time=0.5)
        arc_hint = Arc(radius=0.9, start_angle=0, angle=PI * 1.1, color=ORANGE, stroke_width=3)
        arc_hint.move_to(ax.c2p(1.8, 0.35 * 1.8 * 1.8 + 0.35)).shift(RIGHT * 0.35 + UP * 0.05)
        self.play(Create(arc_hint), run_time=0.65)
        self.wait(d[7] - 0.5 - 0.65)

        self.play(FadeOut(arc_hint), run_time=0.5)
        pic = Text("Circumference × arc length in the limit", font_size=26, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(pic), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(pic), run_time=0.5)
        end = Text("Spin the profile; unroll ribbons of area", font_size=28).to_edge(DOWN)
        self.play(FadeIn(end), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(FadeOut(title), FadeOut(ax), FadeOut(g), FadeOut(strip), FadeOut(end), run_time=0.5)
        self.wait(0.5)
