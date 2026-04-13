from manim import *


class QuadraticFormulaScene(Scene):
    D = [6.27, 6.2, 8.75, 6.87, 6.72, 8.15, 5.75, 7.25, 6.12, 6.8]

    def construct(self):
        d = self.D
        fs = 34

        t0 = Text("Quadratic formula: standard form → roots", font_size=fs)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(FadeOut(t0), run_time=0.55)
        std = MathTex(r"a x^2 + b x + c = 0", r"\quad", r"a \neq 0", font_size=fs)
        std.move_to(UP * 0.3)
        self.play(Write(std), run_time=0.75)
        self.wait(d[1] - 0.75 - 0.55)

        self.play(FadeOut(std), run_time=0.55)
        form = MathTex(
            r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}",
            font_size=fs + 2,
        )
        self.play(Write(form), run_time=0.85)
        self.wait(0.55)
        box = SurroundingRectangle(form, buff=0.15, color=YELLOW)
        self.play(Create(box), run_time=0.55)
        self.wait(d[2] - 0.55 - 0.85 - 0.55 - 0.55)

        self.play(FadeOut(form), FadeOut(box), run_time=0.55)
        sub = MathTex(r"a=1,\ ", r"b=-5,\ ", r"c=6", font_size=fs + 2)
        self.play(Write(sub), run_time=0.75)
        self.wait(d[3] - 0.75 - 0.55)

        self.play(FadeOut(sub), run_time=0.55)
        poly = MathTex(r"x^2 - 5x + 6 = 0", font_size=fs + 4)
        self.play(Write(poly), run_time=0.75)
        self.wait(d[4] - 0.75 - 0.55)

        self.play(poly.animate.to_edge(UP), run_time=0.55)
        disc = MathTex(
            r"b^2 - 4ac = (-5)^2 - 4(1)(6) = 25 - 24 = 1",
            font_size=30,
        )
        disc.next_to(poly, DOWN, buff=0.6)
        self.play(Write(disc), run_time=0.85)
        self.wait(d[5] - 0.85 - 0.55)

        self.play(Indicate(disc, color=GREEN), run_time=0.55)
        msg = Text("Discriminant > 0 → two real roots", font_size=28).next_to(disc, DOWN, buff=0.5)
        self.play(FadeIn(msg), run_time=0.55)
        self.wait(d[6] - 0.55 - 0.55)

        self.play(FadeOut(msg), run_time=0.55)
        roots = MathTex(
            r"x = \frac{5 \pm 1}{2}",
            r"\Rightarrow",
            r"x = 3 \text{ or } x = 2",
            font_size=32,
        )
        roots.next_to(disc, DOWN, buff=0.55)
        self.play(Write(roots), run_time=0.85)
        self.wait(d[7] - 0.85 - 0.55)

        self.play(FadeOut(roots), run_time=0.55)
        fact = MathTex(r"(x-2)(x-3) = 0", font_size=36)
        fact.next_to(disc, DOWN, buff=0.55)
        self.play(Write(fact), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.55)

        self.play(FadeOut(poly), FadeOut(disc), FadeOut(fact), run_time=0.55)
        end = Text("Substitute a, b, c → simplify → both roots", font_size=30)
        self.play(Write(end), run_time=0.75)
        self.wait(d[9] - 0.75 - 0.55)

        self.play(FadeOut(end), run_time=0.55)
        self.wait(0.5)
