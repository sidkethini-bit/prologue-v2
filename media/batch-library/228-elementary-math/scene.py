from manim import *


class RulerMeasureScene(Scene):
    D = [6.17, 6.57, 6.33, 6.25, 6.41, 6.65, 6.01, 7.45, 6.41, 6.87]

    def construct(self):
        d = self.D
        title = Text("Measuring with a ruler", font_size=40, color=TEAL)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.25)
        self.wait(d[0] - 1.25)

        inch_body = Rectangle(width=5.5, height=0.85, color=YELLOW, fill_opacity=0.35, stroke_width=3)
        inch_body.shift(UP * 0.35)
        ticks = VGroup()
        for i in range(7):
            x = -2.75 + i * (5.5 / 6.5)
            h = 0.85 if i in (0, 6) else (0.45 if i % 2 == 0 else 0.28)
            t = Line(
                inch_body.get_corner(DL) + RIGHT * (i * (5.5 / 6.5)),
                inch_body.get_corner(DL) + RIGHT * (i * (5.5 / 6.5)) + UP * h,
                color=WHITE,
                stroke_width=2,
            )
            ticks.add(t)
        inch_lbl = Text("Inches", font_size=32, color=YELLOW)
        inch_lbl.next_to(inch_body, UP, buff=0.15)
        self.play(Create(inch_body), Create(ticks), Write(inch_lbl), run_time=1.5)
        self.wait(d[1] - 1.5)

        sub = Text("Little ticks are fractions of an inch", font_size=28, color=GRAY)
        sub.next_to(inch_body, DOWN, buff=0.55)
        self.play(FadeIn(sub), run_time=0.75)
        self.wait(d[2] - 0.75)

        cm_body = Rectangle(width=5.2, height=0.75, color=BLUE, fill_opacity=0.35, stroke_width=3)
        cm_body.shift(DOWN * 1.35)
        cm_ticks = VGroup()
        for j in range(11):
            xoff = j * (5.2 / 10)
            hh = 0.75 if j in (0, 10) else 0.38
            cm_ticks.add(
                Line(
                    cm_body.get_corner(DL) + RIGHT * xoff,
                    cm_body.get_corner(DL) + RIGHT * xoff + UP * hh,
                    color=WHITE,
                    stroke_width=2,
                )
            )
        cm_lbl = Text("Centimeters", font_size=32, color=BLUE)
        cm_lbl.next_to(cm_body, DOWN, buff=0.15)
        self.play(Create(cm_body), Create(cm_ticks), Write(cm_lbl), run_time=1.5)
        self.wait(d[3] - 1.5)

        tight = Text("Centimeter marks sit closer together", font_size=28, color=GRAY)
        tight.next_to(cm_lbl, DOWN, buff=0.25)
        self.play(FadeIn(tight), run_time=0.75)
        self.wait(d[4] - 0.75)

        zero_tip = Text("Line up the zero end with the start", font_size=28, color=GREEN)
        zero_tip.to_edge(RIGHT, buff=0.35).shift(UP * 1.6)
        self.play(FadeIn(zero_tip), Indicate(ticks[0], scale_factor=1.2), run_time=1.0)
        self.wait(d[5] - 1.0)

        read_tip = Text("Read where the object ends", font_size=28, color=GREEN)
        read_tip.next_to(zero_tip, DOWN, buff=0.2, aligned_edge=LEFT)
        self.play(FadeIn(read_tip), run_time=0.75)
        self.wait(d[6] - 0.75)

        pencil = Rectangle(width=2.4, height=0.35, color=PINK, fill_opacity=0.9, stroke_width=2)
        pencil.next_to(inch_body.get_corner(DL), RIGHT, buff=0).align_to(inch_body, DOWN)
        pencil.shift(UP * 0.05)
        self.play(FadeIn(pencil), run_time=0.75)
        self.wait(d[7] - 0.75)

        arrow = Arrow(
            inch_body.get_corner(DL) + RIGHT * 2.45 + UP * 1.15,
            inch_body.get_corner(DL) + RIGHT * 2.45 + UP * 0.5,
            color=ORANGE,
            buff=0,
            stroke_width=4,
        )
        cap = Text("A bit past 3 in", font_size=26, color=ORANGE)
        cap.next_to(arrow, UP, buff=0.08)
        self.play(GrowFromCenter(arrow), FadeIn(cap), run_time=1.0)
        self.wait(d[8] - 1.0)

        cm_arrow = Arrow(
            cm_body.get_corner(DL) + RIGHT * 2.05 + UP * 1.05,
            cm_body.get_corner(DL) + RIGHT * 2.05 + UP * 0.45,
            color=ORANGE,
            buff=0,
            stroke_width=4,
        )
        cap2 = Text("Near 8 cm", font_size=26, color=ORANGE)
        cap2.next_to(cm_arrow, UP, buff=0.08)
        self.play(GrowFromCenter(cm_arrow), FadeIn(cap2), run_time=1.0)
        self.wait(d[9] - 1.5)
        self.play(
            FadeOut(title),
            FadeOut(inch_body),
            FadeOut(ticks),
            FadeOut(inch_lbl),
            FadeOut(sub),
            FadeOut(cm_body),
            FadeOut(cm_ticks),
            FadeOut(cm_lbl),
            FadeOut(tight),
            FadeOut(zero_tip),
            FadeOut(read_tip),
            FadeOut(pencil),
            FadeOut(arrow),
            FadeOut(cap),
            FadeOut(cm_arrow),
            FadeOut(cap2),
            run_time=0.5,
        )
        self.wait(0.5)
