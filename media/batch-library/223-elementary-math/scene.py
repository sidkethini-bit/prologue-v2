from manim import *


class AlligatorCompareScene(Scene):
    D = [6.07, 6.19, 6.72, 6.43, 5.88, 6.12, 5.83, 6.46, 6.03, 5.19]

    def construct(self):
        d = self.D

        title = Text("Compare numbers", font_size=40, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.5)
        self.wait(d[0] - 1.5)

        gator = Text("Hungry alligator wants the bigger snack!", font_size=26, color=GREEN).next_to(title, DOWN, buff=0.32)
        self.play(FadeIn(gator), run_time=1.5)
        self.wait(d[1] - 1.5)

        nl = NumberLine(x_range=[0, 22, 1], length=10, include_numbers=False, font_size=16, color=GRAY_B).shift(DOWN * 0.45)
        self.play(Create(nl), run_time=1.5)
        self.wait(d[2] - 1.5)

        lbl_r = Text("Right on the line means greater", font_size=24, color=YELLOW).to_edge(DOWN, buff=1.0)
        self.play(FadeIn(lbl_r), run_time=1.0)
        self.wait(d[3] - 1.0)

        d7 = Dot(nl.number_to_point(7), color=RED, radius=0.1)
        d12 = Dot(nl.number_to_point(12), color=BLUE, radius=0.1)
        t7 = MathTex("7", font_size=30).next_to(d7, DOWN, buff=0.18)
        t12 = MathTex("12", font_size=30).next_to(d12, DOWN, buff=0.18)
        mid = (nl.number_to_point(9) + nl.number_to_point(12)) / 2
        mouth = VGroup(
            Line(mid + UP * 0.38 + LEFT * 0.2, nl.number_to_point(11.5) + UP * 0.06, color=YELLOW, stroke_width=5),
            Line(mid + DOWN * 0.38 + LEFT * 0.2, nl.number_to_point(11.5) + DOWN * 0.06, color=YELLOW, stroke_width=5),
        )
        self.play(FadeIn(d7), FadeIn(d12), Write(t7), Write(t12), Create(mouth), run_time=1.5)
        self.wait(d[4] - 1.5)

        chomp = Text("Mouth opens toward 12 — greater!", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.82)
        self.play(FadeIn(chomp), Indicate(mouth, scale_factor=1.08), run_time=1.5)
        self.wait(d[5] - 1.5)

        self.play(FadeOut(VGroup(mouth, chomp, d7, d12, t7, t12, lbl_r)), run_time=0.5)

        d15 = Dot(nl.number_to_point(15), color=PURPLE, radius=0.1)
        d20 = Dot(nl.number_to_point(20), color=TEAL, radius=0.1)
        t15 = MathTex("15", font_size=28).next_to(d15, DOWN, buff=0.18)
        t20 = MathTex("20", font_size=28).next_to(d20, DOWN, buff=0.18)
        mid2 = (nl.number_to_point(16) + nl.number_to_point(20)) / 2
        mouth2 = VGroup(
            Line(mid2 + UP * 0.36 + LEFT * 0.25, nl.number_to_point(19) + UP * 0.05, color=ORANGE, stroke_width=5),
            Line(mid2 + DOWN * 0.36 + LEFT * 0.25, nl.number_to_point(19) + DOWN * 0.05, color=ORANGE, stroke_width=5),
        )
        self.play(FadeIn(d15), FadeIn(d20), Write(t15), Write(t20), Create(mouth2), run_time=1.5)
        self.wait(d[6] - 1.5)

        less_txt = Text("Less-than tips toward the smaller buddy", font_size=24, color=WHITE).to_edge(DOWN, buff=0.82)
        small_mouth = VGroup(
            Line(nl.number_to_point(16) + UP * 0.05, nl.number_to_point(13) + UP * 0.34 + RIGHT * 0.15, color=PINK, stroke_width=5),
            Line(nl.number_to_point(16) + DOWN * 0.05, nl.number_to_point(13) + DOWN * 0.34 + RIGHT * 0.15, color=PINK, stroke_width=5),
        )
        self.play(FadeIn(less_txt), FadeOut(mouth2), Create(small_mouth), Indicate(d15, scale_factor=1.18), run_time=1.5)
        self.wait(d[7] - 1.5)

        self.play(FadeOut(VGroup(d15, d20, t15, t20, small_mouth, less_txt)), run_time=0.5)
        eq = MathTex("6", "=", "6", font_size=44, color=GREEN).move_to(UP * 0.85)
        same = Text("Equal — no chomping needed", font_size=26, color=GRAY_A).next_to(eq, DOWN, buff=0.35)
        self.play(Write(eq), FadeIn(same), run_time=1.5)
        self.wait(d[8] - 1.5)

        tip = Text("Line + alligator = compare fun!", font_size=28, color=BLUE_B).move_to(UP * 0.05)
        self.play(FadeIn(tip), run_time=1.0)
        self.wait(d[9] - 2.0)
        self.play(FadeOut(VGroup(title, gator, nl, eq, same, tip)), run_time=0.5)
        self.wait(0.5)
