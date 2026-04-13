from manim import *


class CompletingSquareAlgebraScene(Scene):
    D = [7.610, 7.274, 7.154, 7.154, 6.314, 8.066, 6.770, 7.058, 6.986, 7.130]

    def construct(self):
        d = self.D
        title = Text("Completing the square", font_size=40, color=BLUE)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.5).to_edge(UP), run_time=0.55)
        e0 = MathTex(r"x^2 + 6x", font_size=48, color=YELLOW).shift(UP * 0.6)
        self.play(Write(e0), run_time=0.9)
        self.wait(d[1] - 0.55 - 0.9)

        half = MathTex(r"\frac{6}{2}=3,\quad 3^2=9", font_size=40, color=GREEN).next_to(e0, DOWN, buff=0.55)
        self.play(Write(half), run_time=1.0)
        self.wait(d[2] - 1.0)

        self.play(FadeOut(half), run_time=0.5)
        e1 = MathTex(r"x^2 + 6x + 9", font_size=48, color=YELLOW).move_to(e0)
        self.play(Transform(e0, e1), run_time=0.85)
        need = Text("We need +9 inside the square pattern", font_size=28, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(need), run_time=0.65)
        self.wait(d[3] - 0.5 - 0.85 - 0.65)

        self.play(FadeOut(need), run_time=0.5)
        e2 = MathTex(r"x^2 + 6x + 9 - 9", font_size=44, color=YELLOW).move_to(e0)
        self.play(Transform(e0, e2), run_time=0.9)
        bal = Text("Add and subtract 9 — net change is zero", font_size=28, color=ORANGE).to_edge(DOWN)
        self.play(FadeIn(bal), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.9 - 0.65)

        self.play(FadeOut(bal), run_time=0.5)
        e3 = MathTex(r"(x+3)^2 - 9", font_size=48, color=GOLD).move_to(e0)
        self.play(Transform(e0, e3), run_time=1.0)
        explain = Text("Perfect square trinomial minus the extra nine", font_size=28, color=WHITE).to_edge(DOWN)
        self.play(FadeIn(explain), run_time=0.7)
        self.wait(d[5] - 0.5 - 1.0 - 0.7)

        self.play(FadeOut(explain), run_time=0.5)
        carry = Text("The −9 stays in the expression as its own term", font_size=28, color=PURPLE).to_edge(DOWN)
        self.play(FadeIn(carry), run_time=0.7)
        self.wait(d[6] - 0.5 - 0.7)

        self.play(FadeOut(carry), run_time=0.5)
        extra = MathTex(r"\ldots + c \ \Rightarrow\ \text{combine constants}", font_size=34, color=TEAL).shift(DOWN * 1.8)
        self.play(Write(extra), run_time=0.95)
        self.wait(d[7] - 0.5 - 0.95)

        self.play(FadeOut(extra), run_time=0.5)
        idea = Text("Half of b, squared — that is the completing constant", font_size=28, color=GREEN).to_edge(DOWN)
        self.play(FadeIn(idea), run_time=0.75)
        self.wait(d[8] - 0.5 - 0.75)

        self.play(FadeOut(idea), run_time=0.5)
        fin = Text("Same +k and −k keeps equality while exposing (x+h)²", font_size=26, color=GOLD).to_edge(DOWN)
        self.play(FadeIn(fin), run_time=0.8)
        self.wait(d[9] - 0.5 - 0.8)

        self.play(FadeOut(fin), FadeOut(e0), FadeOut(title), run_time=0.5)
        self.wait(0.5)
