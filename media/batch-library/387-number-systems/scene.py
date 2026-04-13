from manim import *


class RealNumbersDensityScene(Scene):
    D = [7.25, 5.3, 5.0, 7.33, 6.8, 6.73, 5.98, 6.5, 5.38, 5.9]

    def construct(self):
        d = self.D
        title = Text("Density of real numbers", font_size=40, color=BLUE)
        sub = Text("Always another number between two", font_size=28).next_to(title, DOWN)
        self.play(Write(title), run_time=0.75)
        self.play(FadeIn(sub), run_time=0.65)
        self.wait(d[0] - 0.75 - 0.65)

        self.play(FadeOut(title), FadeOut(sub), run_time=0.45)
        nl = NumberLine(x_range=[0, 3, 1], length=9, include_numbers=True, font_size=24).shift(DOWN * 0.4)
        self.play(Create(nl), run_time=0.85)
        d1 = Dot(nl.n2p(1), color=YELLOW, radius=0.1)
        d2 = Dot(nl.n2p(2), color=YELLOW, radius=0.1)
        l1 = MathTex(r"1", font_size=28).next_to(d1, UP, buff=0.15)
        l2 = MathTex(r"2", font_size=28).next_to(d2, UP, buff=0.15)
        self.play(GrowFromCenter(d1), GrowFromCenter(d2), FadeIn(l1), FadeIn(l2), run_time=0.75)
        self.wait(d[1] - 0.45 - 0.85 - 0.75)

        dm = Dot(nl.n2p(1.5), color=GREEN, radius=0.09)
        lm = MathTex(r"1.5", font_size=26, color=GREEN).next_to(dm, DOWN, buff=0.15)
        self.play(GrowFromCenter(dm), FadeIn(lm), run_time=0.7)
        self.wait(d[2] - 0.7)

        nl_b = NumberLine(x_range=[1, 1.5, 0.125], length=9, include_numbers=True, font_size=20).shift(DOWN * 0.4)
        self.play(
            Transform(nl, nl_b),
            FadeOut(l1),
            FadeOut(l2),
            FadeOut(d2),
            run_time=0.95,
        )
        d1.move_to(nl.n2p(1))
        dm.move_to(nl.n2p(1.5))
        lm.next_to(dm, DOWN, buff=0.12)
        d125 = Dot(nl.n2p(1.25), color=TEAL, radius=0.08)
        l125 = MathTex(r"1.25", font_size=22, color=TEAL).next_to(d125, UP, buff=0.12)
        self.play(GrowFromCenter(d125), FadeIn(l125), run_time=0.75)
        self.wait(d[3] - 0.95 - 0.75)

        nl_c = NumberLine(x_range=[1, 1.25, 0.0625], length=9, include_numbers=True, font_size=18).shift(DOWN * 0.4)
        self.play(Transform(nl, nl_c), FadeOut(dm), FadeOut(lm), run_time=0.95)
        d1.move_to(nl.n2p(1))
        d125.move_to(nl.n2p(1.25))
        l125.next_to(d125, UP, buff=0.1)
        d1125 = Dot(nl.n2p(1.125), color=ORANGE, radius=0.07)
        l1125 = MathTex(r"1.125", font_size=20, color=ORANGE).next_to(d1125, DOWN, buff=0.1)
        self.play(GrowFromCenter(d1125), FadeIn(l1125), run_time=0.75)
        self.wait(d[4] - 0.95 - 0.75)

        self.play(FadeOut(lm), run_time=0.4)
        avg = Text("Average two numbers → one strictly between", font_size=26).to_edge(UP)
        self.play(FadeIn(avg), run_time=0.75)
        self.wait(d[5] - 0.4 - 0.75)

        self.play(FadeOut(avg), run_time=0.45)
        gap = Text("No smallest gap between distinct reals", font_size=30, color=YELLOW)
        self.play(Write(gap), run_time=0.8)
        self.wait(d[6] - 0.45 - 0.8)

        self.play(FadeOut(gap), run_time=0.45)
        mix = Text("Rationals nest; irrationals fill in too", font_size=28)
        self.play(Write(mix), run_time=0.85)
        self.wait(d[7] - 0.45 - 0.85)

        self.play(FadeOut(mix), run_time=0.45)
        cont = Text("We draw ℝ as a continuous line", font_size=30, color=BLUE)
        self.play(Write(cont), run_time=0.8)
        self.wait(d[8] - 0.45 - 0.8)

        self.play(FadeOut(cont), run_time=0.45)
        tiny = Text("Every tiny interval has infinitely many reals", font_size=26)
        self.play(Write(tiny), run_time=0.85)
        self.wait(d[9] - 0.45 - 0.85)

        self.play(
            FadeOut(nl),
            FadeOut(d1),
            FadeOut(d125),
            FadeOut(d1125),
            FadeOut(l125),
            FadeOut(l1125),
            FadeOut(tiny),
            run_time=0.5,
        )
        self.wait(0.5)
