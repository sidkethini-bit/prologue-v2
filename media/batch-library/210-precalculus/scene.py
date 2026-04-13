from manim import *


class RationalGraph210Scene(Scene):
    D = [10.18, 8.64, 8.86, 9.58, 10.15, 8.98, 8.81, 8.02, 8.81, 8.33]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-2, 4, 1],
            x_length=5.5,
            y_length=3.8,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.4)

        def rat_branch(t0, t1):
            return ParametricFunction(
                lambda t: axes.c2p(t, t / (t - 1)),
                t_range=[t0, t1],
                color=BLUE,
                stroke_width=3,
            )

        title = Text("Rational functions", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.62).to_edge(UP), Create(axes), run_time=0.65)
        fx = MathTex(r"y=\frac{x}{x-1}", font_size=34).shift(UP * 1.05)
        self.play(Write(fx), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65)

        self.play(FadeOut(fx), run_time=0.5)
        b1 = rat_branch(-2.8, 0.92)
        b2 = rat_branch(1.08, 2.8)
        x0 = Dot(axes.c2p(0, 0), color=YELLOW)
        self.play(Create(b1), Create(b2), run_time=0.65)
        self.play(FadeIn(x0), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(x0), run_time=0.5)
        yi = Dot(axes.c2p(0, 0), color=GREEN)
        yl = MathTex(r"(0,0)", font_size=26).next_to(yi, UR, buff=0.12)
        self.play(FadeIn(yi), Write(yl), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.5)

        self.play(FadeOut(yi), FadeOut(yl), run_time=0.5)
        va = DashedLine(axes.c2p(1, -1.8), axes.c2p(1, 3.6), color=RED)
        vat = Text("vertical asymptote", font_size=24, color=RED).next_to(va, RIGHT, buff=0.15)
        self.play(Create(va), FadeIn(vat), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.5)

        self.play(FadeOut(vat), run_time=0.5)
        ha = DashedLine(axes.c2p(-2.8, 1), axes.c2p(2.8, 1), color=ORANGE)
        hat = Text("horizontal asymptote", font_size=24, color=ORANGE).next_to(ha, UP, buff=0.12)
        self.play(Create(ha), FadeIn(hat), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.5)

        self.play(FadeOut(hat), run_time=0.5)
        hole_axes = Axes(
            x_range=[-1, 3, 1],
            y_range=[0, 4, 1],
            x_length=3.2,
            y_length=2.2,
            axis_config={"include_tip": False},
        ).to_corner(DR, buff=0.35)
        hole_line = ParametricFunction(
            lambda t: hole_axes.c2p(t, t + 1),
            t_range=[-0.2, 0.95],
            color=TEAL,
            stroke_width=2,
        )
        hole_line2 = ParametricFunction(
            lambda t: hole_axes.c2p(t, t + 1),
            t_range=[1.05, 2.5],
            color=TEAL,
            stroke_width=2,
        )
        open_h = Circle(radius=0.09, color=YELLOW, stroke_width=2, fill_opacity=0).move_to(hole_axes.c2p(1, 2))
        self.play(Create(hole_axes), run_time=0.65)
        self.play(Create(hole_line), Create(hole_line2), FadeIn(open_h), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(hole_axes), FadeOut(hole_line), FadeOut(hole_line2), FadeOut(open_h), run_time=0.5)
        step = Text("Plot intercepts, asymptotes, then holes (open circles)", font_size=24).shift(UP * 0.9)
        self.play(FadeIn(step), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(step), run_time=0.5)
        deg = MathTex(r"\deg N \text{ vs } \deg D \Rightarrow \text{HA / slant}", font_size=28).shift(UP * 0.85)
        self.play(Write(deg), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(deg), run_time=0.5)
        fin = Text("Simplify first — canceled factors become holes, not vertical lines", font_size=24).shift(UP * 0.85)
        self.play(FadeIn(fin), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(FadeOut(fin), FadeOut(b1), FadeOut(b2), FadeOut(va), FadeOut(ha), FadeOut(axes), FadeOut(title), run_time=0.5)
        self.wait(0.5)
