from manim import *


class DiamondTrinomialScene(Scene):
    D = [7.538, 6.002, 7.394, 6.722, 6.794, 6.818, 7.010, 6.026, 6.602, 7.634]

    def construct(self):
        d = self.D
        title = Text("Diamond (X) method", font_size=40, color=PURPLE)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.48).to_edge(UP), run_time=0.55)
        poly = MathTex(r"x^2 + 5x + 6", font_size=48, color=YELLOW).shift(UP * 1.8)
        self.play(Write(poly), run_time=1.0)
        self.wait(d[1] - 0.55 - 1.0)

        center = ORIGIN + UP * 0.15
        top = center + UP * 1.1
        left = center + LEFT * 1.0 + DOWN * 0.55
        right = center + RIGHT * 1.0 + DOWN * 0.55
        bottom = center + DOWN * 1.25
        diamond = VGroup(
            Line(top, left, color=WHITE),
            Line(top, right, color=WHITE),
            Line(left, bottom, color=WHITE),
            Line(right, bottom, color=WHITE),
        )
        ac = MathTex(r"ac = 6", font_size=40, color=BLUE).move_to(top + UP * 0.55)
        self.play(Create(diamond), Write(ac), run_time=1.1)
        self.wait(d[2] - 1.1)

        b_target = MathTex(r"\text{sum} = b = 5", font_size=34, color=GOLD).to_edge(DOWN)
        self.play(Write(b_target), run_time=0.85)
        self.wait(d[3] - 0.85)

        self.play(FadeOut(b_target), run_time=0.5)
        prod_note = Text("Same pair must multiply to 6", font_size=28, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(prod_note), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.65)

        self.play(FadeOut(prod_note), run_time=0.5)
        pairs = MathTex(r"1\cdot6,\quad 2\cdot3", font_size=38, color=WHITE).shift(DOWN * 2.2)
        self.play(Write(pairs), run_time=0.9)
        self.wait(d[5] - 0.5 - 0.9)

        self.play(FadeOut(pairs), run_time=0.5)
        n2 = MathTex(r"2", font_size=44, color=GREEN).move_to(left)
        n3 = MathTex(r"3", font_size=44, color=GREEN).move_to(right)
        sumcheck = MathTex(r"2+3=5,\ 2\cdot3=6", font_size=36, color=GREEN).to_edge(DOWN)
        self.play(Write(n2), Write(n3), Write(sumcheck), run_time=1.1)
        self.wait(d[6] - 0.5 - 1.1)

        self.play(FadeOut(sumcheck), run_time=0.5)
        split = MathTex(r"x^2 + 2x + 3x + 6", font_size=40, color=YELLOW).next_to(poly, DOWN, buff=0.5)
        self.play(Write(split), run_time=1.0)
        self.wait(d[7] - 0.5 - 1.0)

        self.play(FadeOut(split), FadeOut(poly), run_time=0.5)
        factored = MathTex(r"(x+2)(x+3)", font_size=48, color=ORANGE).shift(UP * 1.8)
        self.play(Write(factored), run_time=1.0)
        self.wait(d[8] - 0.5 - 1.0)

        self.play(FadeOut(factored), run_time=0.5)
        recap = Text("Multiply to ac, add to b → split and group", font_size=28, color=GOLD).to_edge(DOWN)
        self.play(Write(recap), run_time=0.85)
        self.wait(d[9] - 0.5 - 0.85)

        self.play(
            FadeOut(recap),
            FadeOut(n2),
            FadeOut(n3),
            FadeOut(diamond),
            FadeOut(ac),
            FadeOut(title),
            run_time=0.5,
        )
        self.wait(0.5)
