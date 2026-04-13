from manim import *


class ComplexFractions241Scene(Scene):
    D = [7.73, 6.41, 6.99, 8.11, 7.9, 8.93, 7.01, 7.97, 8.09, 8.31]

    def construct(self):
        d = self.D

        title = Text("Complex fractions", font_size=40, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.65).to_edge(UP), run_time=0.65)
        goal = Text("One simple numerator / denominator", font_size=28).shift(UP * 1.15)
        self.play(FadeIn(goal), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65)

        self.play(FadeOut(goal), run_time=0.5)
        inner = MathTex(r"\frac{1}{x} + \frac{1}{2}", font_size=36).shift(UP * 0.35)
        outer = MathTex(r"\frac{\quad}{\quad}", font_size=52).move_to(DOWN * 0.45)
        lcd_hint = Text("LCD of all little fractions", font_size=26, color=YELLOW).to_edge(DOWN)
        self.play(Write(inner), run_time=0.65)
        self.play(FadeIn(outer), run_time=0.65)
        self.play(FadeIn(lcd_hint), run_time=0.65)
        self.wait(d[2] - 0.65 * 3 - 0.5)

        self.play(FadeOut(lcd_hint), run_time=0.5)
        lcd = MathTex(r"\text{LCD} = 2x", font_size=38, color=GREEN).shift(DOWN * 1.15)
        self.play(Write(lcd), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.5)

        self.play(FadeOut(lcd), run_time=0.5)
        mul = MathTex(r"\times \frac{2x}{2x}", font_size=40, color=BLUE).shift(RIGHT * 2.6 + DOWN * 0.2)
        self.play(Write(mul), run_time=0.65)
        self.play(Indicate(mul, scale_factor=1.08), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(mul), run_time=0.5)
        ok = Text("Same nonzero factor top & bottom → ratio unchanged", font_size=26).shift(DOWN * 1.05)
        self.play(Write(ok), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.5)

        self.play(FadeOut(ok), run_time=0.5)
        simp = MathTex(r"\Rightarrow \text{expand, combine, factor}", font_size=32).shift(DOWN * 1.0)
        self.play(Write(simp), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(simp), run_time=0.5)
        dom = MathTex(r"x \ne 0,\ x \ne \ldots", font_size=34, color=RED).shift(DOWN * 1.0)
        self.play(Write(dom), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(dom), run_time=0.5)
        use = Text("Rates & rational equations reuse this cleanup", font_size=26).shift(DOWN * 1.0)
        self.play(FadeIn(use), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(use), run_time=0.5)
        steps = Text("LCD → multiply through → simplify", font_size=30, color=GOLD).shift(DOWN * 0.95)
        self.play(Write(steps), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(FadeOut(steps), FadeOut(inner), FadeOut(outer), FadeOut(title), run_time=0.5)
        self.wait(0.5)
