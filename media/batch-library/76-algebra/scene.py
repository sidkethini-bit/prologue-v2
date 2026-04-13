from manim import *


class InequalityNumberLineScene(Scene):
    D = [8.74, 6.87, 6.82, 9.00, 8.21, 5.91, 6.77, 7.32, 7.15, 7.32]

    def construct(self):
        d = self.D
        t0 = Text("Solve & shade on a number line", font_size=36, color=BLUE)
        self.play(Write(t0), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(FadeOut(t0), run_time=0.5)
        eq = MathTex(r"2x-3", r"<", r"5", font_size=40)
        self.play(Write(eq), run_time=1.0)
        self.wait(d[1] - 1.5)

        s1 = MathTex(r"2x", r"<", r"8", font_size=40)
        s1.next_to(eq, DOWN, buff=0.55)
        self.play(FadeIn(s1, shift=UP), run_time=0.75)
        self.play(Indicate(s1, scale_factor=1.05), run_time=0.75)
        self.wait(d[2] - 1.5)

        s2 = MathTex(r"x", r"<", r"4", font_size=44, color=YELLOW)
        s2.next_to(s1, DOWN, buff=0.45)
        self.play(Write(s2), run_time=1.0)
        self.wait(d[3] - 1.0)

        self.play(Indicate(s2[2], scale_factor=1.2), run_time=0.75)
        self.wait(d[4] - 0.75)

        nl = NumberLine(
            x_range=[-1, 7, 1],
            length=9,
            include_numbers=True,
            font_size=24,
        ).shift(DOWN * 1.2)
        self.play(Create(nl), run_time=1.25)
        self.wait(d[5] - 1.25)

        oc = Circle(radius=0.12, color=YELLOW, stroke_width=3, fill_opacity=0)
        oc.move_to(nl.number_to_point(4))
        self.play(GrowFromCenter(oc), run_time=0.65)
        self.wait(d[6] - 0.65)

        shade = Line(nl.number_to_point(-1), nl.number_to_point(3.85), stroke_width=14, color=BLUE, stroke_opacity=0.55)
        self.play(Create(shade), run_time=1.0)
        self.wait(d[7] - 1.0)

        flip = MathTex(r"\times(-)\Rightarrow \text{flip}", font_size=28, color=RED)
        flip.to_edge(UP, buff=0.35)
        self.play(FadeIn(flip), run_time=0.75)
        self.wait(d[8] - 0.75)

        self.play(FadeOut(flip), run_time=0.5)
        done = Text("Shaded ray = solution set", font_size=30, color=GREEN)
        done.next_to(nl, DOWN, buff=0.65)
        self.play(FadeIn(done), run_time=0.75)
        self.wait(d[9] - 1.25)

        self.play(
            FadeOut(done),
            FadeOut(shade),
            FadeOut(oc),
            FadeOut(nl),
            FadeOut(s2),
            FadeOut(s1),
            FadeOut(eq),
            run_time=0.5,
        )
        self.wait(0.5)
