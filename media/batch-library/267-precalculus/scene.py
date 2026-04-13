from manim import *


class PolynomialDegreeRootsScene(Scene):
    D = [8.208, 6.744, 8.232, 7.320, 7.632, 7.776, 7.440, 6.888, 7.368, 8.088]

    def construct(self):
        d = self.D
        title = Text("Polynomial degree, roots, turning points", font_size=32, color=BLUE)
        self.play(Write(title), run_time=0.8)
        self.wait(d[0] - 0.8)
        self.wait(0.65)

        self.play(title.animate.scale(0.48).to_edge(UP), run_time=0.5)
        ax = Axes(
            x_range=[-2.8, 2.8, 1],
            y_range=[-2.2, 2.2, 1],
            x_length=9,
            y_length=4.0,
            axis_config={"include_tip": False, "stroke_width": 2},
        ).shift(DOWN * 0.35)
        self.play(Create(ax), run_time=0.8)
        self.wait(d[1] - 0.5 - 0.8)
        self.wait(0.65)

        g1 = ax.plot(lambda x: 0.65 * x, x_range=[-2.2, 2.2], color=YELLOW)
        t1 = MathTex(r"\deg=1", font_size=32, color=YELLOW).to_corner(UR, buff=0.2)
        self.play(Create(g1), Write(t1), run_time=0.8)
        r1 = Text("At most 1 real root", font_size=26).to_edge(DOWN, buff=0.15)
        self.play(FadeIn(r1), run_time=0.6)
        self.wait(d[2] - 0.8 - 0.6)
        self.wait(0.65)

        self.play(FadeOut(g1), FadeOut(r1), run_time=0.5)
        g2 = ax.plot(lambda x: 0.45 * x * x - 1.1, x_range=[-2.2, 2.2], color=GREEN)
        self.play(Create(g2), Transform(t1, MathTex(r"\deg=2", font_size=32, color=GREEN).to_corner(UR, buff=0.2)), run_time=0.8)
        r2 = Text("Up to 2 roots, 1 turning point", font_size=26).to_edge(DOWN, buff=0.15)
        self.play(FadeIn(r2), run_time=0.6)
        self.wait(d[3] - 0.5 - 0.8 - 0.6)
        self.wait(0.65)

        self.play(FadeOut(g2), FadeOut(r2), run_time=0.5)
        g3 = ax.plot(lambda x: 0.12 * x * (x - 1.4) * (x + 1.5), x_range=[-2.2, 2.2], color=ORANGE)
        self.play(
            Create(g3),
            Transform(t1, MathTex(r"\deg=3", font_size=32, color=ORANGE).to_corner(UR, buff=0.2)),
            run_time=0.9,
        )
        r3 = Text("Up to 3 roots, 2 turning points", font_size=26).to_edge(DOWN, buff=0.15)
        self.play(FadeIn(r3), run_time=0.6)
        self.wait(d[4] - 0.5 - 0.9 - 0.6)
        self.wait(0.65)

        self.play(FadeOut(r3), run_time=0.5)
        bound = MathTex(r"\text{real roots} \le n", font_size=34, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(bound), run_time=0.7)
        self.wait(d[5] - 0.5 - 0.7)
        self.wait(0.65)

        self.play(FadeOut(bound), run_time=0.5)
        tp = MathTex(r"\text{turning points} \le n-1", font_size=34, color=GOLD).to_edge(DOWN, buff=0.35)
        self.play(Write(tp), run_time=0.7)
        self.wait(d[6] - 0.5 - 0.7)
        self.wait(0.65)

        self.play(FadeOut(tp), run_time=0.5)
        der = MathTex(r"P'(x)\ \text{has degree } n-1", font_size=32).to_edge(DOWN, buff=0.32)
        self.play(Write(der), run_time=0.7)
        self.wait(d[7] - 0.5 - 0.7)
        self.wait(0.65)

        self.play(FadeOut(der), run_time=0.5)
        cx = Text("Complex roots may not appear on the x axis", font_size=26).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(cx), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)
        self.wait(0.65)

        self.play(FadeOut(cx), run_time=0.5)
        fin = Text("Higher degree → more wiggles, but bounded by n and n−1", font_size=26, color=TEAL).to_edge(
            DOWN, buff=0.18
        )
        self.play(FadeIn(fin), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(
            FadeOut(title),
            FadeOut(ax),
            FadeOut(g3),
            FadeOut(t1),
            FadeOut(fin),
            run_time=0.5,
        )
        self.wait(0.5)
