from manim import *


class EquivalentFractionScene(Scene):
    D = [6.65, 5.85, 6.01, 6.49, 5.93, 5.77, 5.77, 6.57, 5.77, 6.39]

    def construct(self):
        d = self.D
        title = Text("Equivalent fractions", font_size=40, color=ORANGE)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.25)
        self.wait(d[0] - 1.25)

        r = 1.7
        c = DOWN * 0.1
        plate = Circle(radius=r + 0.12, color=GRAY, stroke_width=3, fill_opacity=0.15)
        plate.move_to(c)
        half = Sector(
            radius=r,
            angle=PI,
            start_angle=PI / 2,
            arc_center=c,
            color=RED,
            fill_opacity=0.75,
            stroke_width=2,
            stroke_color=WHITE,
        )
        lab = MathTex(r"\frac{1}{2}", font_size=48, color=YELLOW)
        lab.next_to(half, LEFT, buff=0.15)
        self.play(Create(plate), FadeIn(half), Write(lab), run_time=1.5)
        self.wait(d[1] - 1.5)

        split = Line(c + UP * r * 0.05 + LEFT * 0.02, c + DOWN * r * 0.95 + LEFT * 0.02, color=YELLOW, stroke_width=3)
        twin_a = Sector(
            radius=r,
            angle=PI / 2,
            start_angle=PI / 2,
            arc_center=c,
            color=RED,
            fill_opacity=0.75,
            stroke_width=2,
            stroke_color=WHITE,
        )
        twin_b = Sector(
            radius=r,
            angle=PI / 2,
            start_angle=PI,
            arc_center=c,
            color=RED,
            fill_opacity=0.75,
            stroke_width=3,
            stroke_color=BLUE,
        )
        self.play(Create(split), FadeOut(half), FadeIn(twin_a), FadeIn(twin_b), run_time=1.25)
        self.wait(d[2] - 1.25)

        self.play(Indicate(VGroup(twin_a, twin_b), scale_factor=1.05), run_time=1.0)
        self.wait(d[3] - 1.0)

        rest = VGroup(
            Sector(
                radius=r,
                angle=PI / 2,
                start_angle=0,
                arc_center=c,
                color=GRAY,
                fill_opacity=0.35,
                stroke_width=1,
            ),
            Sector(
                radius=r,
                angle=PI / 2,
                start_angle=-PI / 2,
                arc_center=c,
                color=GRAY,
                fill_opacity=0.35,
                stroke_width=1,
            ),
        )
        self.play(FadeIn(rest), run_time=1.0)
        self.wait(d[4] - 1.0)

        eq = MathTex(r"\frac{1}{2}", r"=", r"\frac{2}{4}", font_size=44)
        eq.arrange(RIGHT, buff=0.35).to_edge(DOWN, buff=0.45)
        self.play(Write(eq), run_time=1.25)
        self.wait(d[5] - 1.25)

        merged = Sector(
            radius=r,
            angle=PI,
            start_angle=PI / 2,
            arc_center=c,
            color=RED,
            fill_opacity=0.75,
            stroke_width=2,
            stroke_color=WHITE,
        )
        self.play(
            FadeOut(split),
            FadeOut(rest),
            FadeOut(twin_a),
            FadeOut(twin_b),
            FadeIn(merged),
            run_time=1.25,
        )
        self.wait(d[6] - 1.25)

        self.play(Indicate(merged, scale_factor=1.06), run_time=1.0)
        self.wait(d[7] - 1.0)

        tip = Text("Splitting changes the count, not the amount", font_size=30, color=GREEN)
        tip.next_to(title, DOWN, buff=0.15)
        self.play(FadeIn(tip), run_time=0.75)
        self.wait(d[8] - 0.75)

        self.play(Indicate(eq, scale_factor=1.05), run_time=1.0)
        self.wait(d[9] - 1.5)
        self.play(
            FadeOut(title),
            FadeOut(tip),
            FadeOut(plate),
            FadeOut(merged),
            FadeOut(lab),
            FadeOut(eq),
            run_time=0.5,
        )
        self.wait(0.5)
