from manim import *


class PieFractionScene(Scene):
    D = [5.85, 5.69, 5.77, 6.33, 5.69, 5.53, 6.09, 6.17, 5.45, 5.27]

    def construct(self):
        d = self.D
        title = Text("Fractions: parts of a whole", font_size=38, color=PINK)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.25)
        self.wait(d[0] - 1.25)

        r = 1.85
        center = DOWN * 0.15
        pie = Circle(radius=r, color=ORANGE, stroke_width=4, fill_opacity=0.25, fill_color=ORANGE)
        pie.move_to(center)
        self.play(Create(pie), run_time=1.25)
        self.wait(d[1] - 1.25)

        cut_v = Line(center + UP * r, center + DOWN * r, color=WHITE, stroke_width=3)
        self.play(Create(cut_v), run_time=0.75)
        self.wait(d[2] - 0.75)

        left_half = Sector(
            radius=r,
            angle=PI,
            start_angle=PI / 2,
            arc_center=center,
            color=YELLOW,
            fill_opacity=0.65,
            stroke_width=2,
            stroke_color=WHITE,
        )
        lab_half = MathTex(r"\frac{1}{2}", font_size=44, color=YELLOW)
        lab_half.move_to(center + LEFT * 0.65)
        self.play(FadeIn(left_half), Write(lab_half), run_time=1.25)
        self.wait(d[3] - 1.25)

        cut_h = Line(center + LEFT * r, center + RIGHT * r, color=WHITE, stroke_width=3)
        self.play(Create(cut_h), run_time=0.75)
        self.wait(d[4] - 0.75)

        q1 = Sector(
            radius=r,
            angle=PI / 2,
            start_angle=PI / 2,
            arc_center=center,
            color=GREEN,
            fill_opacity=0.7,
            stroke_width=2,
            stroke_color=WHITE,
        )
        lab_q = MathTex(r"\frac{1}{4}", font_size=40, color=GREEN)
        lab_q.move_to(center + UP * 0.55 + RIGHT * 0.55)
        q2 = Sector(
            radius=r,
            angle=PI / 2,
            start_angle=PI,
            arc_center=center,
            color=BLUE,
            fill_opacity=0.65,
            stroke_width=2,
            stroke_color=WHITE,
        )
        lab_two = MathTex(r"\frac{2}{4}", font_size=40, color=BLUE)
        lab_two.move_to(center + DOWN * 0.45)
        self.play(FadeOut(left_half), FadeOut(lab_half), FadeIn(q1), Write(lab_q), run_time=1.25)
        self.wait(d[5] - 1.25)

        self.play(FadeIn(q2), Write(lab_two), run_time=1.25)
        self.wait(d[6] - 1.25)

        bot = Text("Bottom: how many equal slices", font_size=28, color=GRAY)
        bot.to_edge(DOWN, buff=0.35)
        self.play(FadeIn(bot), run_time=0.75)
        self.wait(d[7] - 0.75)

        top = Text("Top: slices we are talking about", font_size=28, color=GRAY)
        top.next_to(bot, UP, buff=0.2)
        self.play(FadeIn(top), run_time=0.75)
        self.wait(d[8] - 0.75)

        self.play(Indicate(VGroup(pie, q1, q2, left_half), scale_factor=1.02), run_time=1.0)
        self.wait(d[9] - 1.5)
        self.play(
            FadeOut(title),
            FadeOut(pie),
            FadeOut(cut_v),
            FadeOut(cut_h),
            FadeOut(left_half),
            FadeOut(q1),
            FadeOut(q2),
            FadeOut(lab_half),
            FadeOut(lab_q),
            FadeOut(lab_two),
            FadeOut(bot),
            FadeOut(top),
            run_time=0.5,
        )
        self.wait(0.5)
