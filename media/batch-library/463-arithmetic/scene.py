from manim import *


class FractionNumberLineAddScene(Scene):
    D = [6.7, 6.05, 5.59, 5.71, 5.52, 6.1, 5.98, 6.05, 6.51, 5.33]

    def construct(self):
        d = self.D

        title = Text("Adding fractions on a number line", font_size=36, color=BLUE)
        self.play(Write(title), run_time=1.3)
        self.wait(d[0] - 1.3)

        self.play(title.animate.to_edge(UP).scale(0.78), run_time=0.5)
        line = Line(LEFT * 4.2 + DOWN * 0.4, RIGHT * 4.2 + DOWN * 0.4, color=WHITE)
        z0 = MathTex(r"0", font_size=36).next_to(line.get_start(), DOWN, buff=0.2)
        z1 = MathTex(r"1", font_size=36).next_to(line.get_end(), DOWN, buff=0.2)
        self.play(Create(line), Write(z0), Write(z1), run_time=1.05)

        def fp(t):
            return line.point_from_proportion(t)

        ticks_thirds = VGroup()
        for k in (1, 2):
            p = fp(k / 3)
            ticks_thirds.add(
                Line(p + UP * 0.12, p + DOWN * 0.12, color=YELLOW)
            )
        self.play(Create(ticks_thirds), run_time=0.65)
        cap = Text("Thirds split the unit", font_size=26).to_edge(DOWN)
        self.play(Write(cap), run_time=0.65)
        self.wait(d[1] - 0.5 - 1.05 - 0.65 - 0.65)

        d_third = Dot(fp(1 / 3), color=YELLOW, radius=0.09)
        lab_third = MathTex(r"\frac{1}{3}", font_size=34).next_to(d_third, UP, buff=0.25)
        self.play(FadeIn(d_third, scale=0.5), Write(lab_third), run_time=0.7)
        self.wait(d[2] - 0.7)

        self.play(FadeOut(cap), run_time=0.35)
        ticks_fourths = VGroup()
        for k in (1, 2, 3):
            p = fp(k / 4)
            ticks_fourths.add(
                Line(p + UP * 0.1, p + DOWN * 0.1, color=GREEN)
            )
        self.play(Create(ticks_fourths), run_time=0.65)
        cap2 = Text("Fourths use a finer grid", font_size=26).to_edge(DOWN)
        self.play(Write(cap2), run_time=0.6)
        self.wait(d[3] - 0.65 - 0.6 - 0.35)

        d_quarter = Dot(fp(1 / 4), color=GREEN, radius=0.09)
        lab_q = MathTex(r"\frac{1}{4}", font_size=34).next_to(d_quarter, UP, buff=0.25)
        self.play(FadeIn(d_quarter, scale=0.5), Write(lab_q), run_time=0.7)
        self.wait(d[4] - 0.7)

        self.play(FadeOut(cap2), run_time=0.35)
        hint = Text(r"Add $\frac{1}{3}+\frac{1}{4}$ by chaining jumps from 0", font_size=28).to_edge(DOWN)
        self.play(Write(hint), run_time=0.85)
        self.play(Indicate(d_third, scale_factor=1.15), Indicate(d_quarter, scale_factor=1.15), run_time=0.9)
        self.wait(d[5] - 0.85 - 0.9 - 0.35)

        self.play(FadeOut(hint), run_time=0.35)
        ticks12 = VGroup()
        for k in range(1, 12):
            p = fp(k / 12)
            ticks12.add(Line(p + UP * 0.08, p + DOWN * 0.08, color=GRAY))
        self.play(Create(ticks12), run_time=1.1)
        cap3 = Text("Use twelfths as a common step size", font_size=26).to_edge(DOWN)
        self.play(Write(cap3), run_time=0.65)
        self.wait(d[6] - 1.1 - 0.65 - 0.35)

        self.play(FadeOut(cap3), run_time=0.35)
        eq1 = MathTex(r"\frac{1}{3}=\frac{4}{12}", font_size=32).to_edge(DOWN)
        eq2 = MathTex(r"\frac{1}{4}=\frac{3}{12}", font_size=32).next_to(eq1, UP, buff=0.2)
        self.play(Write(eq2), run_time=0.75)
        self.play(Write(eq1), run_time=0.75)
        self.wait(d[7] - 0.75 - 0.75 - 0.35)

        self.play(FadeOut(eq1), FadeOut(eq2), run_time=0.35)
        a0 = Arrow(
            fp(0) + UP * 0.55,
            fp(4 / 12) + UP * 0.55,
            buff=0,
            color=YELLOW,
            stroke_width=4,
        )
        lab_a = MathTex(r"4\text{ twelfths}", font_size=28).next_to(a0, UP, buff=0.15)
        self.play(GrowFromCenter(a0), Write(lab_a), run_time=0.85)
        a1 = Arrow(
            fp(4 / 12) + UP * 0.35,
            fp(7 / 12) + UP * 0.35,
            buff=0,
            color=GREEN,
            stroke_width=4,
        )
        lab_b = MathTex(r"+3\text{ twelfths}", font_size=28).next_to(a1, UP, buff=0.12)
        self.play(GrowFromCenter(a1), Write(lab_b), run_time=0.85)
        d_sum = Dot(fp(7 / 12), color=RED, radius=0.1)
        lab_sum = MathTex(r"\frac{7}{12}", font_size=36, color=RED).next_to(d_sum, DOWN, buff=0.3)
        self.play(FadeIn(d_sum, scale=0.5), Write(lab_sum), run_time=0.75)
        self.wait(d[8] - 0.85 - 0.85 - 0.75 - 0.35)

        self.play(FadeOut(lab_a), FadeOut(lab_b), run_time=0.35)
        fin = Text("Number line: place each fraction, then combine the jumps", font_size=30, color=BLUE)
        fin.to_edge(DOWN)
        self.play(Write(fin), run_time=0.95)
        self.wait(d[9] - 0.95 - 0.35)

        self.play(
            FadeOut(fin),
            FadeOut(title),
            FadeOut(line),
            FadeOut(z0),
            FadeOut(z1),
            FadeOut(ticks_thirds),
            FadeOut(ticks_fourths),
            FadeOut(ticks12),
            FadeOut(d_third),
            FadeOut(d_quarter),
            FadeOut(lab_third),
            FadeOut(lab_q),
            FadeOut(a0),
            FadeOut(a1),
            FadeOut(d_sum),
            FadeOut(lab_sum),
            run_time=0.55,
        )
        self.wait(0.5)
