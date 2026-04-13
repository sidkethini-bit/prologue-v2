from manim import *


class ScaleDrawingScene(Scene):
    D = [8.95, 10.03, 9.00, 8.76, 10.47, 9.72, 9.07, 8.91, 8.45, 9.29]

    def construct(self):
        d = self.D

        t0 = Text("Scale drawings & scale factor", font_size=36, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(max(0.01, d[0] - 0.65))

        self.play(FadeOut(t0), run_time=0.5)
        small = VGroup(
            Rectangle(width=2.0, height=1.3, color=WHITE, stroke_width=2),
            Line(LEFT * 0.4 + UP * 0.2, RIGHT * 0.4 + UP * 0.2, color=GRAY),
            Line(LEFT * 0.4 + DOWN * 0.35, RIGHT * 0.4 + DOWN * 0.35, color=GRAY),
        ).shift(LEFT * 1.8)
        sc = Text("Plan ≠ real house — scale links them", font_size=26, color=YELLOW).to_edge(UP)
        self.play(FadeIn(sc), FadeIn(small), run_time=0.75)
        self.wait(max(0.01, d[1] - 0.75 - 0.5))

        self.play(FadeOut(sc), run_time=0.5)
        k1 = MathTex(r"k > 1", font_size=40, color=GREEN).shift(UP * 1.5)
        en = Text("Enlargement", font_size=28, color=GREEN).next_to(k1, DOWN)
        big = small.copy().scale(1.65).shift(RIGHT * 0.8)
        self.play(FadeIn(k1), FadeIn(en), TransformFromCopy(small, big), run_time=0.95)
        self.wait(max(0.01, d[2] - 0.95 - 0.5))

        self.play(FadeOut(k1), FadeOut(en), FadeOut(big), run_time=0.5)
        k2 = MathTex(r"0<k<1", font_size=38, color=ORANGE).shift(UP * 1.4)
        re = Text("Reduction", font_size=28, color=ORANGE).next_to(k2, DOWN)
        tiny = small.copy().scale(0.55).shift(RIGHT * 0.5)
        self.play(FadeIn(k2), FadeIn(re), TransformFromCopy(small, tiny), run_time=0.95)
        self.wait(max(0.01, d[3] - 0.95 - 0.5))

        self.play(FadeOut(k2), FadeOut(re), FadeOut(tiny), run_time=0.5)
        prop = Text("Matching sides stay proportional", font_size=28, color=TEAL).to_edge(UP)
        a1 = Line(small[0].get_corner(UL), small[0].get_corner(UR), color=YELLOW, stroke_width=4)
        self.play(FadeIn(prop), Create(a1), run_time=0.75)
        self.wait(max(0.01, d[4] - 0.75 - 0.5))

        self.play(FadeOut(prop), FadeOut(a1), run_time=0.5)
        ang = Text("Angles match; only lengths scale", font_size=28, color=GOLD).to_edge(UP)
        self.play(FadeIn(ang), run_time=0.65)
        self.wait(max(0.01, d[5] - 0.65 - 0.5))

        self.play(FadeOut(ang), run_time=0.5)
        ruler = Text("1 in on paper = 4 ft in the room (example)", font_size=26, color=BLUE_B).to_edge(UP)
        self.play(FadeIn(ruler), run_time=0.65)
        self.wait(max(0.01, d[6] - 0.65 - 0.5))

        self.play(FadeOut(ruler), run_time=0.5)
        ar = MathTex(r"\text{area scales by }k^2", font_size=34, color=RED).shift(UP * 1.3)
        self.play(Write(ar), run_time=0.75)
        self.wait(max(0.01, d[7] - 0.75 - 0.5))

        self.play(FadeOut(ar), run_time=0.5)
        clr = Text("Write scale clearly: model vs reality", font_size=28, color=MAROON).to_edge(UP)
        self.play(FadeIn(clr), run_time=0.65)
        self.wait(max(0.01, d[8] - 0.65 - 0.5))

        self.play(FadeOut(clr), run_time=0.5)
        fin = Text("One factor stretches every length", font_size=32, color=PURPLE_A)
        self.play(FadeIn(fin), run_time=0.65)
        self.wait(max(0.01, d[9] - 0.65 - 0.5 - 0.55 - 0.5))

        self.play(FadeOut(fin), FadeOut(small), run_time=0.55)
        self.wait(0.5)
