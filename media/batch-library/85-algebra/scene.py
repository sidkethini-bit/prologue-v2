from manim import *


class Discriminant85Scene(Scene):
    D = [7.54, 7.66, 7.61, 7.56, 7.83, 7.01, 8.14, 6.96, 7.27, 6.48]

    def construct(self):
        d = self.D

        disc = MathTex(r"\Delta = b^2 - 4ac", font_size=44, color=YELLOW).to_edge(UP)
        self.play(Write(disc), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(disc.animate.scale(0.75).to_corner(UL), run_time=0.65)
        form = MathTex(r"y = ax^2 + bx + c", font_size=38).shift(UP * 1.5)
        cap = Text("x-intercepts = real roots", font_size=28).next_to(form, DOWN, buff=0.35)
        self.play(Write(form), run_time=0.65)
        self.play(FadeIn(cap), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65 - 0.65)

        self.play(FadeOut(form), FadeOut(cap), run_time=0.5)
        ax1 = Axes(
            x_range=[-3, 3, 1],
            y_range=[-1, 3, 1],
            x_length=6.0,
            y_length=3.2,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.35)
        g1 = ax1.plot(lambda x: 0.5 * x * x - 0.8, x_range=[-2.5, 2.5], color=BLUE)
        dtxt = MathTex(r"\Delta > 0", font_size=36, color=GREEN).to_edge(DOWN)
        self.play(Create(ax1), run_time=0.65)
        self.play(Create(g1), run_time=0.65)
        self.play(Write(dtxt), run_time=0.65)
        d1 = Dot(ax1.c2p(-1.26, 0), color=RED)
        d2 = Dot(ax1.c2p(1.26, 0), color=RED)
        self.play(FadeIn(d1), FadeIn(d2), run_time=0.65)
        self.wait(d[2] - 0.65 * 4 - 0.5)

        self.play(FadeOut(g1), FadeOut(d1), FadeOut(d2), FadeOut(dtxt), run_time=0.5)
        g2 = ax1.plot(lambda x: 0.5 * x * x, x_range=[-2.5, 2.5], color=ORANGE)
        dt2 = MathTex(r"\Delta = 0", font_size=36, color=YELLOW).to_edge(DOWN)
        v = Dot(ax1.c2p(0, 0), color=RED)
        self.play(Create(g2), run_time=0.65)
        self.play(Write(dt2), FadeIn(v), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(g2), FadeOut(v), FadeOut(dt2), run_time=0.5)
        g3 = ax1.plot(lambda x: 0.5 * x * x + 1.0, x_range=[-2.5, 2.5], color=PURPLE)
        dt3 = MathTex(r"\Delta < 0", font_size=36, color=RED).to_edge(DOWN)
        self.play(Create(g3), run_time=0.65)
        self.play(Write(dt3), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(dt3), run_time=0.5)
        qf = MathTex(
            r"x = \frac{-b \pm \sqrt{b^2-4ac}}{2a}",
            font_size=32,
        ).shift(DOWN * 1.35)
        self.play(Write(qf), run_time=1.0)
        self.play(Indicate(qf, scale_factor=1.03), run_time=0.65)
        self.wait(d[5] - 1.0 - 0.65 - 0.5)

        self.play(FadeOut(qf), run_time=0.5)
        g4 = ax1.plot(lambda x: 0.45 * x * x + 0.15 * x + 0.9, x_range=[-2.5, 2.5], color=TEAL)
        self.play(ReplacementTransform(g3, g4), run_time=0.65)
        lift = Text("Lifted parabola → no x-crossing", font_size=26).to_edge(DOWN)
        self.play(FadeIn(lift), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(lift), FadeOut(g4), run_time=0.5)
        tip = Text("Compute b² − 4ac first to expect 2, 1, or 0 real roots", font_size=28)
        self.play(Write(tip), run_time=1.0)
        self.wait(d[7] - 1.0 - 0.5)

        self.play(FadeOut(tip), run_time=0.5)
        cx = MathTex(r"\sqrt{\Delta} \text{ imaginary}", font_size=34, color=PINK).shift(DOWN * 1.0)
        self.play(Write(cx), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(cx), FadeOut(ax1), run_time=0.5)
        fin = Text("Graph + discriminant together tell the root story", font_size=30)
        self.play(FadeIn(fin), run_time=0.65)
        self.play(Indicate(disc, scale_factor=1.05), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(fin), FadeOut(disc), run_time=0.5)
        self.wait(0.5)
