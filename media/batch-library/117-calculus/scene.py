from manim import *


class USubstitution117Scene(Scene):
    D = [6.99, 6.77, 7.11, 7.63, 6.67, 7.37, 5.88, 6.05, 6.46, 5.45]

    def construct(self):
        d = self.D
        title = Text("Integration by substitution", font_size=40, weight=BOLD).to_edge(UP)

        eq0 = MathTex(
            r"\int 2x \cos(x^2)\,dx",
            font_size=36,
        ).shift(UP * 0.8)
        ubox = SurroundingRectangle(eq0, color=ORANGE, buff=0.08)
        u_def = MathTex(r"u = x^2", font_size=34, color=ORANGE).next_to(eq0, DOWN, buff=0.5)
        du_line = MathTex(r"du = 2x\,dx", font_size=34, color=ORANGE).next_to(u_def, DOWN, buff=0.25)
        eq1 = MathTex(r"=\int \cos(u)\,du", font_size=36, color=YELLOW).shift(DOWN * 1.2)
        eq2 = MathTex(r"=\sin(u)+C", font_size=36, color=GREEN).next_to(eq1, DOWN, buff=0.35)
        eq3 = MathTex(r"=\sin(x^2)+C", font_size=36, color=BLUE).next_to(eq2, DOWN, buff=0.35)

        x_tag = Text("x world", font_size=26, color=BLUE).to_corner(DR).shift(LEFT * 0.3 + UP * 0.2)
        u_tag = Text("u world", font_size=26, color=ORANGE).next_to(x_tag, UP, buff=0.15)

        self.play(Write(title), run_time=0.5)
        self.play(Write(eq0), run_time=0.5)
        self.wait(max(0, d[0] - 1.0))

        hint = Text("Inner function times its derivative", font_size=28).next_to(eq0, UP, buff=0.2)
        self.play(Write(hint), run_time=0.5)
        self.play(Create(ubox), run_time=0.5)
        self.wait(max(0, d[1] - 1.0))

        self.play(FadeOut(hint), run_time=0.5)
        self.play(Write(u_def), FadeIn(u_tag), run_time=0.5)
        self.play(Write(du_line), run_time=0.5)
        self.wait(max(0, d[2] - 1.5))

        self.play(FadeIn(x_tag), run_time=0.5)
        self.play(Indicate(du_line, scale_factor=1.05), run_time=0.5)
        self.wait(max(0, d[3] - 1.0))

        self.play(Write(eq1), run_time=0.5)
        ubox2 = SurroundingRectangle(eq1, color=ORANGE, buff=0.08)
        self.play(Transform(ubox, ubox2), run_time=0.5)
        self.wait(max(0, d[4] - 1.0))

        self.play(Write(eq2), run_time=0.5)
        self.play(Indicate(eq2, scale_factor=1.05), run_time=0.5)
        self.wait(max(0, d[5] - 1.0))

        self.play(Write(eq3), run_time=0.5)
        self.play(Indicate(eq3, scale_factor=1.05), run_time=0.5)
        self.wait(max(0, d[6] - 1.0))

        trail = Text("Orange u tracks the swapped pieces", font_size=26, color=ORANGE).to_edge(DOWN, buff=0.6)
        self.play(Write(trail), run_time=0.5)
        self.wait(max(0, d[7] - 0.5))

        nick = Text("u-substitution", font_size=32, color=GREEN).move_to(trail)
        self.play(ReplacementTransform(trail, nick), run_time=0.5)
        self.wait(max(0, d[8] - 0.5))

        self.wait(max(0, d[9] - 2.0))
        self.play(
            FadeOut(VGroup(title, eq0, ubox, u_def, du_line, eq1, eq2, eq3, x_tag, u_tag, nick)),
            run_time=0.5,
        )
        self.wait(0.5)
