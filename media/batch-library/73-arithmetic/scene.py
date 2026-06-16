from manim import *


class SquareRootScene(Scene):
    D = [6.05, 5.08, 7.03, 5.45, 6.35, 5.6, 6.95, 6.2, 6.28, 5.67]

    def construct(self):
        d = self.D
        title = Text("Square Roots", font_size=42, color=BLUE)
        sub = Text("Finding the side length of a square", font_size=28, color=GRAY)
        sub.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(sub), run_time=1.5)
        self.wait(d[0] - 1.5)

        self.play(FadeOut(sub), title.animate.scale(0.6).to_edge(UP, buff=0.3), run_time=0.5)
        prompt = MathTex(r"A = \;?", font_size=44).to_edge(UL, buff=0.8)
        self.play(Write(prompt), run_time=0.5)
        self.wait(d[1] - 1.0)

        self.play(FadeOut(prompt), run_time=0.3)
        sq = Square(side_length=3.0, color=GREEN, fill_opacity=0.3)
        area_lbl = MathTex(r"A = 25", font_size=44).next_to(sq, UP, buff=0.35)
        self.play(Create(sq), Write(area_lbl), run_time=1.25)
        cap = Text("What side length gives area 25?", font_size=26).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(cap), run_time=0.5)
        self.wait(d[2] - 2.05)

        self.play(FadeOut(cap), run_time=0.3)
        brace = Brace(sq, LEFT, color=GRAY)
        s = MathTex(r"s = 5", font_size=48, color=YELLOW).next_to(sq, RIGHT, buff=0.6)
        self.play(Create(brace), Write(s), run_time=1.0)
        self.wait(d[3] - 1.3)

        eqn = MathTex(r"\sqrt{25} = 5", font_size=52).to_edge(DOWN, buff=0.5)
        self.play(Write(eqn), run_time=1.25)
        self.wait(d[4] - 1.25)

        inv = MathTex(r"5^2 = 25", font_size=40, color=TEAL).next_to(eqn, UP, buff=0.35)
        self.play(Write(inv), run_time=1.0)
        self.wait(d[5] - 1.0)

        self.play(
            FadeOut(sq), FadeOut(area_lbl), FadeOut(s),
            FadeOut(eqn), FadeOut(inv), FadeOut(brace),
            run_time=0.5,
        )
        sq2 = Square(side_length=2.8, color=TEAL, fill_opacity=0.25)
        a36 = MathTex(r"A = 36", font_size=40).next_to(sq2, UP, buff=0.3)
        brace2 = Brace(sq2, LEFT, color=GRAY)
        s6 = MathTex(r"s = 6", font_size=40, color=YELLOW).next_to(sq2, RIGHT, buff=0.5)
        self.play(Create(sq2), Write(a36), run_time=0.8)
        self.play(Create(brace2), Write(s6), run_time=0.8)
        eq36 = MathTex(r"\sqrt{36} = 6", font_size=44).to_edge(DOWN, buff=0.5)
        self.play(Write(eq36), run_time=0.8)
        self.wait(d[6] - 2.9)

        self.play(
            FadeOut(sq2), FadeOut(a36), FadeOut(s6),
            FadeOut(brace2), FadeOut(eq36),
            run_time=0.5,
        )
        geo = Text("Area in, side length out", font_size=36, color=BLUE).shift(UP * 0.5)
        note = Text("The square root reverses squaring", font_size=28).next_to(geo, DOWN, buff=0.4)
        self.play(FadeIn(geo), FadeIn(note), run_time=0.75)
        self.wait(d[7] - 1.25)

        self.play(FadeOut(note), FadeOut(geo), run_time=0.3)
        rad = MathTex(r"\sqrt{25}", font_size=72)
        eq_out = MathTex(r"= 5", font_size=52).next_to(rad, RIGHT, buff=0.25)
        self.play(Write(rad), run_time=0.8)
        self.play(Write(eq_out), run_time=0.7)
        self.wait(d[8] - 1.8)

        self.play(FadeOut(rad), FadeOut(eq_out), run_time=0.3)
        takeaway = Text("Key Takeaway", font_size=34, color=GOLD).shift(UP * 1.0)
        msg = Text("The square root of A is the side length", font_size=26)
        msg2 = Text("of a square with area A", font_size=26)
        msg.next_to(takeaway, DOWN, buff=0.4)
        msg2.next_to(msg, DOWN, buff=0.15)
        self.play(FadeIn(takeaway), FadeIn(msg), FadeIn(msg2), run_time=0.8)
        self.wait(d[9] - 1.1)

        self.play(FadeOut(takeaway), FadeOut(msg), FadeOut(msg2), FadeOut(title), run_time=0.5)
        self.wait(0.5)
