from manim import *


class AbsoluteValueInequalityScene(Scene):
    D = [7.898, 6.41, 6.626, 6.194, 6.578, 6.266, 6.074, 7.034, 6.554, 6.842]

    def construct(self):
        d = self.D

        ex = MathTex(r"|x - 3| < 2", font_size=44, color=YELLOW).to_edge(UP)
        self.play(Write(ex), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(ex.animate.scale(0.85).shift(UP * 0.1), run_time=0.55)
        cmp = MathTex(r"-2 < x - 3 < 2", font_size=38, color=WHITE).next_to(ex, DOWN, buff=0.4)
        self.play(Write(cmp), run_time=0.85)
        self.wait(d[1] - 0.55 - 0.85)

        cmp2 = MathTex(r"1 < x < 5", font_size=38, color=GREEN).next_to(cmp, DOWN, buff=0.35)
        self.play(Write(cmp2), run_time=0.75)
        self.wait(d[2] - 0.75)

        self.play(FadeOut(cmp), FadeOut(cmp2), run_time=0.5)
        ex2 = MathTex(r"|x - 3| > 2", font_size=40, color=ORANGE).next_to(ex, DOWN, buff=0.35)
        self.play(Write(ex2), run_time=0.7)
        self.wait(d[3] - 0.5 - 0.7)

        orform = MathTex(r"x - 3 < -2 \;\;\text{or}\;\; x - 3 > 2", font_size=30, color=WHITE).shift(UP * 0.15)
        self.play(Write(orform), run_time=0.9)
        self.wait(d[4] - 0.9)

        self.play(FadeOut(orform), FadeOut(ex2), run_time=0.5)
        nl = NumberLine(
            x_range=[-1, 7, 1],
            length=10,
            include_numbers=True,
            font_size=22,
        ).shift(DOWN * 0.55)
        self.play(Create(nl), run_time=0.95)
        open1 = Circle(radius=0.12, color=RED, stroke_width=3).move_to(nl.number_to_point(1))
        open5 = Circle(radius=0.12, color=RED, stroke_width=3).move_to(nl.number_to_point(5))
        seg = Line(nl.number_to_point(1), nl.number_to_point(5), color=YELLOW, stroke_width=10)
        self.play(Create(open1), Create(open5), GrowFromCenter(seg), run_time=0.85)
        self.wait(d[5] - 0.5 - 0.95 - 0.85)

        self.play(FadeOut(seg), FadeOut(open1), FadeOut(open5), run_time=0.5)
        ray_l = Arrow(nl.number_to_point(0), nl.number_to_point(-0.8), buff=0.08, color=BLUE, stroke_width=6)
        ray_r = Arrow(nl.number_to_point(6), nl.number_to_point(6.8), buff=0.08, color=BLUE, stroke_width=6)
        self.play(GrowFromCenter(ray_l), GrowFromCenter(ray_r), run_time=0.75)
        self.wait(d[6] - 0.5 - 0.75)

        self.play(FadeOut(ray_l), FadeOut(ray_r), run_time=0.5)
        test = Text("Test a value inside each piece", font_size=26, color=TEAL).to_edge(DOWN)
        self.play(Write(test), run_time=0.6)
        self.wait(d[7] - 0.5 - 0.6)

        self.play(FadeOut(test), run_time=0.45)
        dist = Text("Absolute value = distance on the line", font_size=24, color=GOLD).to_edge(DOWN)
        self.play(FadeIn(dist), run_time=0.65)
        self.wait(d[8] - 0.45 - 0.65)

        self.play(FadeOut(dist), run_time=0.45)
        fin = Text("Compound form ↔ two cases", font_size=28, color=GREEN).to_edge(DOWN)
        self.play(Write(fin), run_time=0.6)
        self.wait(d[9] - 0.45 - 0.6 - 0.55 - 0.5)

        self.play(FadeOut(fin), FadeOut(ex), FadeOut(nl), run_time=0.55)
        self.wait(0.5)
