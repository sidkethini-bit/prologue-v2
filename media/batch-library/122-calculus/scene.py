from manim import *


class TaylorSeries122Scene(Scene):
    D = [6.58, 6.41, 6.53, 6.82, 6.84, 6.82, 7.06, 6.53, 6.60, 6.22]

    def construct(self):
        d = self.D
        title = Text("Taylor polynomial builds term by term", font_size=34, weight=BOLD).to_edge(UP)

        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-1, 7, 2],
            x_length=9,
            y_length=4.2,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.15)

        f_true = axes.plot(lambda x: np.exp(x), color=BLUE, x_range=[-3, 2.0])
        p0 = axes.plot(lambda x: np.ones_like(x), color=GREY, x_range=[-3, 2.0])
        p1 = axes.plot(lambda x: 1 + x, color=TEAL, x_range=[-3, 2.0])
        p2 = axes.plot(lambda x: 1 + x + x ** 2 / 2, color=GREEN, x_range=[-3, 2.0])
        p3 = axes.plot(lambda x: 1 + x + x ** 2 / 2 + x ** 3 / 6, color=YELLOW, x_range=[-3, 2.0])

        cen = Dot(axes.c2p(0, 1), color=WHITE)
        lab = MathTex(r"a=0", font_size=28).next_to(cen, UL, buff=0.08)

        self.play(Write(title), run_time=0.5)
        self.play(Create(axes), run_time=0.5)
        self.wait(max(0, d[0] - 1.0))

        self.play(Create(f_true), run_time=0.5)
        self.play(FadeIn(cen), Write(lab), run_time=0.5)
        self.wait(max(0, d[1] - 1.0))

        self.play(Create(p0), run_time=0.5)
        self.play(Indicate(cen, scale_factor=1.3), run_time=0.5)
        self.wait(max(0, d[2] - 1.0))

        self.play(ReplacementTransform(p0, p1), run_time=0.5)
        self.play(Indicate(p1, scale_factor=1.02), run_time=0.5)
        self.wait(max(0, d[3] - 1.0))

        self.play(ReplacementTransform(p1, p2), run_time=0.5)
        self.wait(max(0, d[4] - 0.5))

        self.play(ReplacementTransform(p2, p3), run_time=0.5)
        self.play(Indicate(f_true, scale_factor=1.01), run_time=0.5)
        self.wait(max(0, d[5] - 1.0))

        match = Text("Higher degree hugs the curve longer", font_size=26).to_edge(DOWN, buff=0.45)
        self.play(Write(match), run_time=0.5)
        self.wait(max(0, d[6] - 0.5))

        self.play(FadeOut(match), run_time=0.5)
        rem = Text("Remainder shrinks as terms accumulate", font_size=26).to_edge(DOWN, buff=0.45)
        self.play(Write(rem), run_time=0.5)
        self.wait(max(0, d[7] - 0.5))

        self.play(FadeOut(rem), run_time=0.5)
        vis = Text("Near a, polynomial tracks the graph", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.45)
        self.play(Write(vis), run_time=0.5)
        self.wait(max(0, d[8] - 0.5))

        self.wait(max(0, d[9] - 2.0))
        self.play(
            FadeOut(VGroup(title, axes, f_true, p3, cen, lab, vis)),
            run_time=0.5,
        )
        self.wait(0.5)
