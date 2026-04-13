from manim import *


class SquareRootScene(Scene):
    D = [6.05, 5.08, 7.03, 5.45, 6.35, 5.6, 6.95, 6.2, 6.28, 5.67]

    def construct(self):
        d = self.D
        t = Text("Square root = side of a square", font_size=38, color=BLUE)
        self.play(Write(t), run_time=1.5)
        self.wait(d[0] - 1.5)

        self.play(FadeOut(t), run_time=0.5)
        sq = Square(side_length=3.0, color=GREEN, fill_opacity=0.3)
        area_lbl = MathTex(r"A = 25", font_size=44).next_to(sq, UP, buff=0.35)
        self.play(Create(sq), Write(area_lbl), run_time=1.25)
        self.wait(d[1] - 1.75)

        q = Text("Side × side = 25", font_size=34).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(q), run_time=0.75)
        self.wait(d[2] - 1.25)

        self.play(FadeOut(q), run_time=0.5)
        s = MathTex(r"s = 5", font_size=48, color=YELLOW)
        s.next_to(sq, RIGHT, buff=0.6)
        brace = Brace(sq, LEFT, color=GRAY)
        self.play(Create(brace), Write(s), run_time=1.0)
        self.wait(d[3] - 1.5)

        self.play(FadeOut(brace), run_time=0.5)
        eqn = MathTex(r"\sqrt{25} = 5", font_size=52).to_edge(DOWN, buff=0.5)
        self.play(Write(eqn), run_time=1.25)
        self.wait(d[4] - 1.75)

        inv = MathTex(r"5^2 = 25", font_size=40).next_to(eqn, UP, buff=0.35)
        self.play(Write(inv), run_time=1.0)
        self.wait(d[5] - 1.5)

        self.play(FadeOut(sq), FadeOut(area_lbl), FadeOut(s), FadeOut(eqn), FadeOut(inv), run_time=0.5)
        sq2 = Square(side_length=2.8, color=TEAL, fill_opacity=0.25)
        a36 = MathTex(r"A = 36", font_size=40).next_to(sq2, UP)
        s6 = MathTex(r"s = 6", font_size=40).next_to(sq2, RIGHT)
        self.play(Create(sq2), Write(a36), Write(s6), run_time=1.25)
        self.wait(d[6] - 1.75)

        self.play(FadeOut(sq2), FadeOut(a36), FadeOut(s6), run_time=0.5)
        geo = Text("Area in → side length out", font_size=36)
        self.play(FadeIn(geo), run_time=0.75)
        self.wait(d[7] - 1.25)

        self.play(FadeOut(geo), run_time=0.5)
        rad = MathTex(r"\sqrt{\quad\;}", font_size=72)
        inner = MathTex(r"25", font_size=36).move_to(rad.get_center() + DOWN * 0.12 + LEFT * 0.05)
        self.play(Write(rad), FadeIn(inner), run_time=1.25)
        self.wait(d[8] - 1.75)

        out = MathTex(r"= 5", font_size=52).next_to(rad, RIGHT, buff=0.25)
        self.play(Write(out), run_time=1.0)
        self.wait(d[9] - 1.5)

        self.play(FadeOut(rad), FadeOut(inner), FadeOut(out), run_time=0.5)
        self.wait(0.5)
