from manim import *


class RatioProportionScene(Scene):
    D = [6.2, 5.75, 7.48, 4.4, 6.12, 7.17, 6.95, 7.25, 6.05, 6.2]

    def construct(self):
        d = self.D
        title = Text("Ratios and proportions", font_size=42, color=BLUE)
        self.play(Write(title), run_time=1.5)
        self.wait(d[0] - 1.5)

        self.play(FadeOut(title), run_time=0.5)
        r_small = Rectangle(width=2.0, height=3.0, color=YELLOW, fill_opacity=0.35)
        r_small.shift(LEFT * 2.5)
        self.play(Create(r_small), run_time=1.0)
        self.wait(d[1] - 1.5)

        r_big = Rectangle(width=4.0, height=6.0, color=GREEN, fill_opacity=0.25)
        r_big.shift(RIGHT * 1.8)
        self.play(Create(r_big), run_time=1.0)
        self.wait(d[2] - 1.5)

        prop = Text("Proportion: same shape, scaled", font_size=32).to_edge(UP, buff=0.35)
        self.play(FadeIn(prop), run_time=0.75)
        self.wait(d[3] - 1.25)

        self.play(FadeOut(prop), run_time=0.5)
        arr = Arrow(LEFT * 0.2, RIGHT * 0.2, buff=0).next_to(r_small, RIGHT, buff=0.3)
        sf = Text("×2", font_size=36, color=ORANGE).next_to(arr, UP, buff=0.1)
        self.play(GrowFromCenter(arr), FadeIn(sf), run_time=0.75)
        self.wait(d[4] - 1.25)

        w1 = MathTex(r"2", font_size=36).next_to(r_small, DOWN, buff=0.2)
        h1 = MathTex(r"3", font_size=36).next_to(r_small, LEFT, buff=0.2)
        w2 = MathTex(r"4", font_size=36).next_to(r_big, DOWN, buff=0.2)
        h2 = MathTex(r"6", font_size=36).next_to(r_big, RIGHT, buff=0.2)
        self.play(Write(w1), Write(h1), Write(w2), Write(h2), run_time=1.25)
        self.wait(d[5] - 1.75)

        self.play(Indicate(VGroup(w1, w2), scale_factor=1.1), run_time=0.75)
        self.play(Indicate(VGroup(h1, h2), scale_factor=1.1), run_time=0.75)
        self.wait(d[6] - 2.0)

        ratio = MathTex(r"\frac{2}{3} = \frac{4}{6}", font_size=44).to_edge(DOWN, buff=0.5)
        self.play(Write(ratio), run_time=1.25)
        self.wait(d[7] - 1.75)

        note = Text("Equivalent ratios predict missing sides", font_size=28, color=GRAY).to_edge(DOWN, buff=0.15)
        self.play(FadeIn(note), run_time=0.75)
        self.wait(d[8] - 1.25)

        box = SurroundingRectangle(VGroup(r_small, r_big), color=BLUE, buff=0.2)
        self.play(Create(box), run_time=0.75)
        self.wait(d[9] - 1.25)

        self.play(FadeOut(box), FadeOut(note), FadeOut(ratio), FadeOut(arr), FadeOut(sf), run_time=0.5)
        self.play(FadeOut(r_small), FadeOut(r_big), FadeOut(w1), FadeOut(h1), FadeOut(w2), FadeOut(h2), run_time=0.5)
        self.wait(0.5)
