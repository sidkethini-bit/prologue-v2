from manim import *


class RationalSimplifyScene(Scene):
    D = [7.97, 6.77, 6.89, 7.80, 6.70, 8.57, 7.44, 7.56, 8.28, 7.34]

    def construct(self):
        d = self.D
        title = Text("Simplify rational expressions", font_size=34, color=BLUE)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(FadeOut(title), run_time=0.5)
        f0 = MathTex(r"\frac{x^2-4}{x+2}", font_size=44)
        self.play(Write(f0), run_time=1.0)
        self.wait(d[1] - 1.5)

        fac = MathTex(r"=\frac{(x-2)(x+2)}{x+2}", font_size=38).next_to(f0, DOWN, buff=0.5)
        self.play(Write(fac), run_time=1.25)
        self.wait(d[2] - 1.75)

        self.play(Indicate(fac, scale_factor=1.04), run_time=0.75)
        self.wait(d[3] - 0.75)

        simp = MathTex(r"=x-2", font_size=44, color=GREEN).next_to(fac, DOWN, buff=0.45)
        self.play(Write(simp), run_time=1.0)
        self.wait(d[4] - 1.0)

        hole = MathTex(r"x\neq-2", font_size=32, color=RED).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(hole), run_time=0.75)
        self.wait(d[5] - 0.75)

        self.play(Indicate(hole, scale_factor=1.05), run_time=0.75)
        self.wait(d[6] - 0.75)

        self.play(FadeOut(hole), run_time=0.5)
        note = Text("Factor first, then cancel", font_size=28).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(note), run_time=0.75)
        self.wait(d[7] - 1.25)

        self.play(FadeOut(note), run_time=0.5)
        opp = MathTex(r"a-x=-(x-a)", font_size=32).to_edge(DOWN, buff=0.45)
        self.play(Write(opp), run_time=1.0)
        self.wait(d[8] - 1.0)

        self.play(FadeOut(opp), run_time=0.5)
        fin = Text("Lowest terms, domain noted", font_size=28, color=GREEN).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(fin), run_time=0.75)
        self.wait(d[9] - 1.25)

        self.play(
            FadeOut(fin),
            FadeOut(simp),
            FadeOut(fac),
            FadeOut(f0),
            run_time=0.5,
        )
        self.wait(0.5)
