from manim import *


class PEMDASScene(Scene):
    D = [8.07, 8.15, 6.05, 7.25, 7.17, 5.9, 5.45, 4.55, 5.67, 6.73]

    def construct(self):
        d = self.D
        title = Text("Order of Operations", font_size=42, color=BLUE)
        self.play(Write(title), run_time=2.0)
        self.wait(d[0] - 2.0)

        self.play(FadeOut(title), run_time=0.5)
        pem = Text("PEMDAS", font_size=48, color=YELLOW)
        sub = Text("Parentheses → Exponents → ×÷ → +−", font_size=28).next_to(pem, DOWN)
        grp = VGroup(pem, sub)
        self.play(FadeIn(pem), run_time=0.75)
        self.play(FadeIn(sub), run_time=0.75)
        self.wait(d[1] - 2.0)

        self.play(FadeOut(grp), run_time=0.5)
        expr = MathTex(r"2", r"+", r"3", r"\times", r"4", font_size=56)
        expr.arrange(RIGHT, buff=0.2)
        self.play(Write(expr), run_time=1.25)
        self.wait(d[2] - 1.75)

        q = Text("Which first: + or × ?", font_size=36, color=GRAY)
        q.next_to(expr, DOWN, buff=0.6)
        self.play(FadeIn(q), run_time=0.75)
        self.wait(d[3] - 1.25)

        self.play(FadeOut(q), run_time=0.5)
        prod = VGroup(expr[2], expr[3], expr[4])
        box = SurroundingRectangle(prod, color=GREEN, buff=0.12)
        rule = Text("Multiply before add", font_size=32, color=GREEN).next_to(expr, UP)
        self.play(FadeIn(rule), Create(box), run_time=1.0)
        self.wait(d[4] - 1.5)

        self.play(Indicate(prod, scale_factor=1.15), run_time=1.0)
        self.wait(d[5] - 1.5)

        expr2 = MathTex(r"2", r"+", r"12", font_size=56)
        expr2.arrange(RIGHT, buff=0.2)
        expr2.move_to(expr)
        self.play(ReplacementTransform(expr, expr2), FadeOut(box), FadeOut(rule), run_time=1.25)
        self.wait(d[6] - 1.75)

        eq = MathTex(r"=", font_size=56)
        fourteen = MathTex(r"14", font_size=56)
        expr3 = VGroup(eq, fourteen).arrange(RIGHT, buff=0.2).next_to(expr2, RIGHT, buff=0.35)
        full = VGroup(expr2, expr3)
        full.move_to(ORIGIN)
        self.play(Write(expr3), run_time=1.0)
        self.wait(d[7] - 1.5)

        hi = SurroundingRectangle(full, color=BLUE, buff=0.15)
        self.play(Create(hi), run_time=0.75)
        self.wait(d[8] - 1.25)

        self.play(FadeOut(hi), FadeOut(full), run_time=0.5)
        paren = MathTex(r"(2 + 3) \times 4", font_size=52)
        note = Text("Parentheses group first", font_size=30).next_to(paren, DOWN)
        self.play(Write(paren), run_time=1.25)
        self.play(FadeIn(note), run_time=0.75)
        self.wait(d[9] - 2.5)

        self.play(FadeOut(paren), FadeOut(note), run_time=0.5)
        self.wait(0.5)
