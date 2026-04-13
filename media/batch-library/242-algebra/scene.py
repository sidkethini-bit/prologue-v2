from manim import *


class RationalRoot242Scene(Scene):
    D = [7.71, 7.63, 7.75, 7.39, 7.68, 8.11, 6.41, 6.75, 6.48, 7.35]

    def construct(self):
        d = self.D

        title = Text("Rational Root Theorem", font_size=40, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.68).to_edge(UP), run_time=0.65)
        rule = MathTex(r"\text{candidates: }\pm\frac{p}{q}", font_size=38).shift(UP * 1.0)
        pq = MathTex(r"p\mid a_0,\quad q\mid a_n", font_size=34).next_to(rule, DOWN, buff=0.35)
        self.play(Write(rule), run_time=0.65)
        self.play(Write(pq), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65 - 0.65)

        self.play(FadeOut(pq), run_time=0.5)
        test = Text("Still test each candidate — list is possible, not guaranteed", font_size=26).shift(UP * 0.15)
        self.play(FadeIn(test), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.5)

        self.play(FadeOut(test), run_time=0.5)
        poly = MathTex(r"2x^3-5x^2+x+2", font_size=36, color=BLUE).shift(UP * 0.55)
        self.play(Write(poly), run_time=0.65)
        lst = MathTex(r"\pm1,\pm2,\pm\frac12", font_size=34).next_to(poly, DOWN, buff=0.4)
        self.play(Write(lst), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(lst), run_time=0.5)
        hit = MathTex(r"x=2:\ f(2)=0", font_size=36, color=GREEN).shift(DOWN * 0.35)
        self.play(Write(hit), run_time=0.65)
        fac = MathTex(r"(x-2)(\cdots)", font_size=32).next_to(hit, DOWN, buff=0.35)
        self.play(Write(fac), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(hit), FadeOut(fac), run_time=0.5)
        alt = Text("No hit on the list? Irrational or complex roots may remain", font_size=24).shift(DOWN * 0.25)
        self.play(FadeIn(alt), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.5)

        self.play(FadeOut(alt), run_time=0.5)
        save = Text("Narrows guesses instead of trying every real number", font_size=26).shift(DOWN * 0.3)
        self.play(Write(save), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(save), run_time=0.5)
        sign = Text("Include + and − for each p/q", font_size=28).shift(DOWN * 0.35)
        self.play(FadeIn(sign), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(sign), run_time=0.5)
        combo = MathTex(r"f(c)=0 \Leftrightarrow \text{root}", font_size=32, color=YELLOW).shift(DOWN * 0.35)
        self.play(Write(combo), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(combo), FadeOut(poly), run_time=0.5)
        fin = Text("Systematic p/q testing beats random guessing", font_size=28).shift(DOWN * 0.25)
        self.play(FadeIn(fin), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(FadeOut(fin), FadeOut(rule), FadeOut(title), run_time=0.5)
        self.wait(0.5)
