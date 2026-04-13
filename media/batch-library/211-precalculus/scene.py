from manim import *


class BinomialTheorem211Scene(Scene):
    D = [8.52, 7.68, 9.12, 8.83, 8.74, 8.83, 7.97, 7.95, 9.24, 9.31]

    def construct(self):
        d = self.D
        title = Text("Binomial theorem & Pascal", font_size=36, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.62).to_edge(UP), run_time=0.65)
        r0 = MathTex("1", font_size=36).shift(UP * 0.35)
        self.play(FadeIn(r0), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65)

        self.play(FadeOut(r0), run_time=0.5)
        row1 = MathTex("1\\quad 1", font_size=34).shift(UP * 0.2)
        row2 = MathTex("1\\quad 2\\quad 1", font_size=34).next_to(row1, DOWN, buff=0.35)
        self.play(Write(row1), run_time=0.65)
        self.play(Write(row2), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(row1), FadeOut(row2), run_time=0.5)
        row3 = MathTex("1\\quad 3\\quad 3\\quad 1", font_size=32).shift(UP * 0.15)
        row4 = MathTex("1\\quad 4\\quad 6\\quad 4\\quad 1", font_size=28).next_to(row3, DOWN, buff=0.3)
        self.play(Write(row3), run_time=0.65)
        self.play(Write(row4), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(row3), FadeOut(row4), run_time=0.5)
        link = MathTex(r"(a+b)^n \leftrightarrow \text{row } n", font_size=32).shift(UP * 0.35)
        self.play(Write(link), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.5)

        self.play(FadeOut(link), run_time=0.5)
        sq = MathTex(r"(a+b)^2 = a^2 + 2ab + b^2", font_size=30).shift(UP * 0.3)
        self.play(Write(sq), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.5)

        self.play(FadeOut(sq), run_time=0.5)
        gen = MathTex(
            r"(a+b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k",
            font_size=28,
        ).shift(UP * 0.25)
        self.play(Write(gen), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(gen), run_time=0.5)
        sym = MathTex(r"\binom{n}{k} = \binom{n}{n-k}", font_size=34).shift(UP * 0.35)
        self.play(Write(sym), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(sym), run_time=0.5)
        use = Text("Triangle rows give coefficients without long multiplication", font_size=26).shift(UP * 0.25)
        self.play(FadeIn(use), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(use), run_time=0.5)
        combo = Text("n choose k counts which b's you pick from n factors", font_size=24).shift(UP * 0.2)
        self.play(Write(combo), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(FadeOut(combo), FadeOut(title), run_time=0.5)
        self.wait(0.5)
