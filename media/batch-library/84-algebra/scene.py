from manim import *


class CompletingSquare84Scene(Scene):
    D = [7.51, 7.27, 7.06, 6.65, 6.46, 6.19, 7.97, 7.01, 7.2, 6.24]

    def construct(self):
        d = self.D

        title = Text("Completing the square", font_size=40, weight=BOLD).to_edge(UP)
        sub = Text("Build a perfect square trinomial", font_size=28).next_to(title, DOWN)
        self.play(Write(title), run_time=1.0)
        self.play(FadeIn(sub, shift=DOWN * 0.2), run_time=0.65)
        self.wait(d[0] - 1.0 - 0.65)

        self.play(FadeOut(title), FadeOut(sub), run_time=0.5)
        expr = MathTex(r"x^2 + 6x", font_size=44).to_edge(UP)
        self.play(Write(expr), run_time=1.0)
        origin = LEFT * 1.8 + DOWN * 0.2
        big = Square(side_length=1.5, color=BLUE, fill_opacity=0.35, stroke_width=2).move_to(
            origin + RIGHT * 0.75 + UP * 0.75
        )
        lx = MathTex(r"x", font_size=30).next_to(big, LEFT, buff=0.12)
        ly = MathTex(r"x", font_size=30).next_to(big, DOWN, buff=0.12)
        self.play(Create(big), run_time=0.65)
        self.play(Write(lx), Write(ly), run_time=0.65)
        self.wait(d[1] - 1.0 - 0.65 - 0.65 - 0.5)

        r1 = Rectangle(width=0.9, height=1.5, color=GREEN, fill_opacity=0.3, stroke_width=2).next_to(
            big, RIGHT, buff=0
        )
        r2 = Rectangle(width=1.5, height=0.9, color=GREEN, fill_opacity=0.3, stroke_width=2).next_to(
            big, DOWN, buff=0
        )
        self.play(FadeIn(r1, shift=RIGHT * 0.2), run_time=0.65)
        self.play(FadeIn(r2, shift=DOWN * 0.2), run_time=0.65)
        lbl3 = MathTex(r"3", font_size=28).next_to(r1, RIGHT, buff=0.08)
        lbl3b = MathTex(r"3", font_size=28).next_to(r2, DOWN, buff=0.08)
        self.play(Write(lbl3), Write(lbl3b), run_time=0.65)
        self.wait(d[2] - 0.65 * 3 - 0.5)

        hole = Square(side_length=0.9, color=BLACK, fill_opacity=0.15, stroke_width=2, stroke_color=GRAY).next_to(
            big, DR, buff=0
        )
        hole_lbl = Text("missing corner", font_size=24, color=YELLOW).next_to(hole, RIGHT, buff=0.25)
        self.play(Create(hole), run_time=0.65)
        self.play(Write(hole_lbl), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.65)

        self.play(FadeOut(hole_lbl), run_time=0.5)
        fill_sq = Square(side_length=0.9, color=YELLOW, fill_opacity=0.45, stroke_width=2).move_to(hole.get_center())
        nine = MathTex(r"3^2=9", font_size=32).next_to(fill_sq, RIGHT, buff=0.35)
        self.play(GrowFromCenter(fill_sq), run_time=0.65)
        self.play(Write(nine), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.65 - 0.5)

        tiles = VGroup(big, r1, r2, fill_sq)
        brace = Brace(tiles, DOWN, buff=0.15)
        side_lbl = MathTex(r"x+3", font_size=34).next_to(brace, DOWN, buff=0.12)
        self.play(Create(brace), run_time=0.65)
        self.play(Write(side_lbl), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.65)

        self.play(FadeOut(brace), FadeOut(side_lbl), run_time=0.5)
        alg = MathTex(r"\frac{6}{2}=3,\quad 3^2=9", font_size=36).shift(DOWN * 1.2)
        self.play(Write(alg), run_time=1.0)
        bal = Text("Add 9 to both sides in algebra", font_size=28).next_to(alg, DOWN, buff=0.35)
        self.play(FadeIn(bal), run_time=0.65)
        self.wait(d[6] - 1.0 - 0.65 - 0.5)

        self.play(FadeOut(alg), FadeOut(bal), run_time=0.5)
        story = Text("Tiles rearrange into one square ↔ algebra adds (b/2)²", font_size=26).move_to(DOWN * 1.15)
        self.play(Write(story), run_time=1.0)
        self.wait(d[7] - 1.0 - 0.5)

        self.play(FadeOut(story), run_time=0.5)
        fact = MathTex(r"(x+3)^2", font_size=44, color=YELLOW).next_to(expr, DOWN, buff=0.5)
        self.play(Write(fact), run_time=0.65)
        self.play(Indicate(fact, scale_factor=1.08), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.65 - 0.5)

        self.play(
            FadeOut(expr),
            FadeOut(fact),
            FadeOut(tiles),
            FadeOut(lx),
            FadeOut(ly),
            FadeOut(lbl3),
            FadeOut(lbl3b),
            FadeOut(nine),
            run_time=0.5,
        )
        end = Text("Match pictures to symbols — completing the square clicks", font_size=30)
        self.play(Write(end), run_time=1.0)
        self.wait(d[9] - 1.0 - 0.5)

        self.play(FadeOut(end), run_time=0.5)
        self.wait(0.5)
