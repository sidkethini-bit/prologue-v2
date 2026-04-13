from manim import *


class MixedImproperScene(Scene):
    D = [7.76, 5.83, 7.49, 6.2, 7.76, 9.14, 8.13, 6.75, 6.75, 6.57]

    def construct(self):
        d = self.D

        t0 = Text("Mixed number = whole + fraction", font_size=32, color=BLUE)
        self.play(Write(t0), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(FadeOut(t0), run_time=0.5)
        mixed = MathTex(r"2\frac{1}{3}", font_size=64)
        expl = Text("2 wholes + 1 third", font_size=28).next_to(mixed, DOWN)
        self.play(Write(mixed), run_time=0.65)
        self.play(FadeIn(expl), run_time=0.55)
        self.wait(d[1] - 0.5 - 0.65 - 0.55)

        self.play(FadeOut(expl), run_time=0.5)
        imp_lbl = Text("Improper: top ≥ bottom", font_size=30)
        self.play(Write(imp_lbl), run_time=0.7)
        self.wait(d[2] - 0.5 - 0.7)

        self.play(FadeOut(imp_lbl), run_time=0.5)
        imp = MathTex(r"\frac{7}{3}", font_size=64, color=RED)
        imp.next_to(mixed, RIGHT, buff=1.2)
        note = Text("7 > 3", font_size=30, color=YELLOW).next_to(imp, DOWN)
        self.play(FadeIn(imp), Write(note), run_time=0.75)
        self.wait(d[3] - 0.5 - 0.75)

        self.play(FadeOut(note), run_time=0.5)
        step = Text("× denominator, + numerator", font_size=26).to_edge(DOWN)
        self.play(Write(step), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.65)

        self.play(FadeOut(step), run_time=0.5)
        eq = MathTex(r"2\times 3 + 1 = 7", font_size=40).move_to(UP * 0.3)
        self.play(Write(eq), run_time=0.8)
        arr = Arrow(UP * 0.05, DOWN * 0.9, buff=0)
        self.play(GrowFromCenter(arr), run_time=0.55)
        self.wait(d[5] - 0.5 - 0.8 - 0.55)

        self.play(FadeOut(eq), FadeOut(arr), run_time=0.55)
        div_txt = Text("7 ÷ 3 = 2 remainder 1", font_size=30)
        self.play(Write(div_txt), run_time=0.75)
        self.wait(d[6] - 0.55 - 0.75)

        self.play(FadeOut(div_txt), run_time=0.5)
        back = MathTex(r"2\frac{1}{3}", font_size=56, color=GREEN).move_to(DOWN * 0.8)
        self.play(Write(back), run_time=0.7)
        self.wait(d[7] - 0.5 - 0.7)

        self.play(FadeOut(back), run_time=0.5)
        pies = Text("Same amount, different look", font_size=30)
        self.play(Write(pies), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(pies), run_time=0.5)
        same = Text("Value unchanged — just rewrite", font_size=30, color=GOLD)
        self.play(Write(same), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65 - 0.55 - 0.5)

        self.play(
            FadeOut(same), FadeOut(mixed), FadeOut(imp), run_time=0.55,
        )
        self.wait(0.5)
