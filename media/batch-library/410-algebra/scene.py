from manim import *


class PolynomialOperationsScene(Scene):
    D = [7.55, 5.15, 6.72, 4.77, 4.25, 6.35, 6.8, 6.35, 6.65, 6.2]

    def construct(self):
        d = self.D
        fs = 32

        h = Text("Polynomials: like terms & operations", font_size=fs + 2)
        self.play(Write(h), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(FadeOut(h), run_time=0.55)
        p1 = MathTex(r"2x^2", r"+", r"3x", font_size=fs + 10)
        p1[0].set_color(RED)
        p1[2].set_color(BLUE)
        p2 = MathTex(r"x^2", r"-", r"x", font_size=fs + 10)
        p2[0].set_color(RED)
        p2[2].set_color(BLUE)
        row = VGroup(p1, Text("+", font_size=fs + 8), p2).arrange(RIGHT, buff=0.25)
        self.play(Write(p1), run_time=0.65)
        self.play(FadeIn(row[1]), Write(p2), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65 - 0.55)

        self.play(row.animate.shift(UP * 0.6), run_time=0.55)
        tip = Text("Match colors ⇔ same power of x", font_size=26, color=YELLOW).to_edge(DOWN)
        self.play(FadeIn(tip), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.55)

        self.play(FadeOut(tip), run_time=0.55)
        s2 = MathTex(r"3x^2", font_size=fs + 14, color=RED).shift(DOWN * 0.9)
        b1 = Brace(VGroup(p1[0], p2[0]), DOWN, color=RED)
        self.play(Create(b1), FadeIn(s2), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.55)

        self.play(FadeOut(b1), FadeOut(s2), run_time=0.55)
        sx = MathTex(r"2x", font_size=fs + 14, color=BLUE).shift(DOWN * 0.9)
        b2 = Brace(VGroup(p1[2], p2[2]), DOWN, color=BLUE)
        self.play(Create(b2), FadeIn(sx), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.55)

        self.play(FadeOut(b2), FadeOut(sx), FadeOut(row), run_time=0.55)
        sub = MathTex(r"(2x^2+3x) - (x^2-x) = 2x^2+3x - x^2 + x", font_size=28)
        sub.to_edge(UP)
        self.play(Write(sub), run_time=0.85)
        self.wait(d[5] - 0.85 - 0.55)

        self.play(FadeOut(sub), run_time=0.55)
        mul = Text("Multiply: distribute each term", font_size=28).to_edge(UP)
        self.play(FadeIn(mul), run_time=0.65)
        step = MathTex(r"(x+1)(x-2) = x^2 -2x + x - 2", font_size=30).shift(DOWN * 0.2)
        self.play(Write(step), run_time=0.85)
        self.wait(d[6] - 0.65 - 0.85 - 0.55)

        self.play(FadeOut(mul), run_time=0.55)
        fin_poly = MathTex(r"= x^2 - x - 2", font_size=fs + 12).next_to(step, DOWN, buff=0.35)
        self.play(Write(fin_poly), run_time=0.75)
        self.wait(d[7] - 0.75 - 0.55)

        self.play(FadeOut(step), FadeOut(fin_poly), run_time=0.55)
        like = Text("Like terms ⇔ same exponent on x", font_size=28, color=GREEN)
        self.play(Write(like), run_time=0.75)
        self.wait(d[8] - 0.75 - 0.55)

        self.play(FadeOut(like), run_time=0.55)
        org = Text("Line up by degree so nothing vanishes by accident", font_size=26)
        self.play(Write(org), run_time=0.75)
        self.wait(d[9] - 0.75 - 0.55)

        self.play(FadeOut(org), run_time=0.55)
        self.wait(0.5)
