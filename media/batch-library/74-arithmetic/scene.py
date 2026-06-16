from manim import *


class SignedNumbersLineScene(Scene):
    D = [6.42, 6.28, 6.05, 5.67, 5.53, 5.98, 5.83, 6.58, 5.6, 6.58]

    def construct(self):
        d = self.D
        title = Text("Negatives on a number line", font_size=40, color=BLUE)
        self.play(Write(title), run_time=1.5)
        self.wait(d[0] - 1.5)

        self.play(FadeOut(title), run_time=0.5)
        nl = NumberLine(
            x_range=[-5, 7, 1],
            length=12,
            include_numbers=True,
            font_size=28,
        )
        nl.shift(UP * 0.2)
        self.play(Create(nl), run_time=1.5)
        self.wait(d[1] - 2.0)

        z = Dot(nl.number_to_point(0), color=YELLOW, radius=0.12)
        zl = Text("Start", font_size=26).next_to(z, UP, buff=0.15)
        self.play(FadeIn(z), FadeIn(zl), run_time=0.75)
        self.wait(d[2] - 1.25)

        self.play(FadeOut(zl), run_time=0.5)
        a = Dot(nl.number_to_point(5), color=GREEN, radius=0.12)
        self.play(FadeIn(a), run_time=0.75)
        self.wait(d[3] - 1.25)

        ar1 = Arrow(nl.number_to_point(5), nl.number_to_point(2), buff=0.08, color=RED)
        cap = MathTex(r"+(-3)", font_size=32, color=RED).next_to(ar1, UP, buff=0.1)
        self.play(GrowFromCenter(ar1), FadeIn(cap), run_time=1.0)
        b = Dot(nl.number_to_point(2), color=GREEN, radius=0.12)
        self.play(FadeIn(b), run_time=0.75)
        self.wait(d[4] - 2.25)

        self.play(FadeOut(ar1), FadeOut(cap), FadeOut(a), FadeOut(b), run_time=0.5)
        c = Dot(nl.number_to_point(2), color=GREEN, radius=0.12)
        self.play(FadeIn(c), run_time=0.75)
        ar2 = Arrow(nl.number_to_point(2), nl.number_to_point(-2), buff=0.08, color=ORANGE)
        cap2 = MathTex(r"-4", font_size=34, color=ORANGE).next_to(ar2, UP, buff=0.1)
        self.play(GrowFromCenter(ar2), FadeIn(cap2), run_time=1.0)
        d0 = Dot(nl.number_to_point(-2), color=GREEN, radius=0.12)
        self.play(FadeIn(d0), run_time=0.75)
        self.wait(d[5] - 2.25)

        self.play(FadeOut(ar2), FadeOut(cap2), FadeOut(c), FadeOut(d0), run_time=0.5)
        note = Text("Minus a negative → flip direction", font_size=30).to_edge(UP, buff=0.3)
        self.play(FadeIn(note), run_time=0.75)
        self.wait(d[6] - 1.25)

        self.play(FadeOut(note), run_time=0.5)
        e = Dot(nl.number_to_point(2), color=GREEN, radius=0.12)
        self.play(FadeIn(e), run_time=0.75)
        ar3 = Arrow(nl.number_to_point(2), nl.number_to_point(5), buff=0.08, color=GREEN)
        cap3 = MathTex(r"-(-3)", font_size=32, color=GREEN).next_to(ar3, UP, buff=0.1)
        self.play(GrowFromCenter(ar3), FadeIn(cap3), run_time=1.0)
        f = Dot(nl.number_to_point(5), color=GREEN, radius=0.12)
        self.play(FadeIn(f), run_time=0.75)
        self.wait(d[7] - 2.25)

        self.play(FadeOut(ar3), FadeOut(cap3), FadeOut(e), FadeOut(f), run_time=0.5)
        sumtxt = Text("Each +/− is a move along the line", font_size=32).to_edge(UP, buff=0.3)
        self.play(FadeIn(sumtxt), run_time=0.75)
        self.wait(d[8] - 1.25)

        self.play(FadeOut(sumtxt), Indicate(nl, scale_factor=1.02), run_time=1.0)
        self.wait(d[9] - 1.5)

        self.play(FadeOut(nl), run_time=0.5)
        self.wait(0.5)
