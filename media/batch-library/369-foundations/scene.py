from manim import *


class EqualityScaleScene(Scene):
    D = [5.17, 4.35, 5.02, 5.17, 5.17, 4.35, 5.25, 5.85, 6.22]

    def construct(self):
        d = self.D
        t = Text("Equality in an equation", font_size=40, color=BLUE)
        self.play(Write(t), run_time=1.6)
        self.wait(d[0] - 1.6)

        self.play(FadeOut(t), run_time=0.35)
        scale_txt = Text("A balance scale models equality", font_size=30).to_edge(UP)
        self.play(Write(scale_txt), run_time=1.1)
        self.wait(d[1] - 1.45)

        fulcrum = Triangle(fill_opacity=0.6, color=GREY_B).scale(0.25).rotate(PI).shift(DOWN * 1.85)
        beam = Line(LEFT * 2.4, RIGHT * 2.4, color=GREY).shift(UP * 0.35)
        left_cord = Line(beam.get_start() + DOWN * 0.05, beam.get_start() + DOWN * 0.85, color=GREY)
        right_cord = Line(beam.get_end() + DOWN * 0.05, beam.get_end() + DOWN * 0.85, color=GREY)
        left_pan = Rectangle(width=1.4, height=0.35, color=BLUE, fill_opacity=0.2).next_to(left_cord, DOWN, buff=0.02)
        right_pan = Rectangle(width=1.4, height=0.35, color=BLUE, fill_opacity=0.2).next_to(right_cord, DOWN, buff=0.02)
        self.play(Create(fulcrum), Create(beam), run_time=0.85)
        self.play(Create(left_cord), Create(left_pan), run_time=0.55)
        self.wait(d[2] - 0.85 - 0.55)

        lhs = Text("x + 2", font_size=32, color=YELLOW).move_to(left_pan.get_center() + UP * 0.45)
        self.play(FadeIn(lhs, shift=UP), run_time=0.9)
        self.wait(d[3] - 0.9)

        self.play(Create(right_cord), Create(right_pan), run_time=0.65)
        rhs = Text("5", font_size=32, color=YELLOW).move_to(right_pan.get_center() + UP * 0.45)
        self.play(FadeIn(rhs, shift=UP), run_time=0.75)
        self.wait(d[4] - 0.65 - 0.75)

        level = Text("Equal quantities: level beam", font_size=26, color=GREEN).next_to(scale_txt, DOWN, buff=0.15)
        self.play(Write(level), run_time=0.95)
        self.play(Indicate(VGroup(lhs, rhs), color=GREEN), run_time=0.65)
        self.wait(d[5] - 0.95 - 0.65)

        add_txt = Text("Add the same weight to both pans", font_size=26).to_edge(DOWN)
        ld = Dot(color=GOLD).scale(1.1).next_to(lhs, RIGHT, buff=0.1)
        rd = Dot(color=GOLD).scale(1.1).next_to(rhs, LEFT, buff=0.1)
        self.play(Write(add_txt), FadeIn(ld, shift=DOWN), FadeIn(rd, shift=DOWN), run_time=1.05)
        self.wait(d[6] - 1.05)

        self.play(FadeOut(ld), FadeOut(rd), FadeOut(add_txt), run_time=0.35)
        rem_txt = Text("Remove the same amount from each side", font_size=26).to_edge(DOWN)
        self.play(Write(rem_txt), run_time=1.0)
        self.play(lhs.animate.shift(DOWN * 0.05), rhs.animate.shift(DOWN * 0.05), run_time=0.5)
        self.wait(d[7] - 0.35 - 1.0 - 0.5)

        self.play(FadeOut(rem_txt), run_time=0.3)
        same = Text("Same value, not the same symbols", font_size=28, color=TEAL).to_edge(DOWN)
        self.play(Write(same), run_time=1.05)
        self.play(Indicate(VGroup(lhs, rhs), color=TEAL), run_time=0.55)
        self.wait(d[8] - 0.3 - 1.05 - 0.55 - 0.45 - 1.0 - 0.6 - 0.5 - 0.5)
        self.play(FadeOut(scale_txt), FadeOut(level), FadeOut(same), run_time=0.45)
        tip = Text("Keep the scale balanced with every step", font_size=28, color=BLUE_B)
        self.play(Write(tip), run_time=1.0)
        self.play(Indicate(beam, color=BLUE), run_time=0.6)
        self.wait(0.5)
        self.play(
            FadeOut(VGroup(fulcrum, beam, left_cord, right_cord, left_pan, right_pan, lhs, rhs, tip)),
            run_time=0.5,
        )
        self.wait(0.5)
