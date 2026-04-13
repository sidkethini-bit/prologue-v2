from manim import *


class QuadraticParabolaScene(Scene):
    D = [7.056, 6.216, 4.848, 6.744, 4.632, 5.328, 4.608, 7.296]

    def construct(self):
        d = self.D
        S = {str(i): 0.65 for i in range(7)}

        title = Text("Quadratic → parabola", font_size=42, color=GOLD).to_edge(UP, buff=0.35)
        sub = Text("The graph of y equals a x squared plus b x plus c", font_size=26, color=WHITE).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=2.0)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=1.8)
        self.wait(d[0] - 3.8)
        self.play(FadeOut(title), FadeOut(sub), run_time=S["0"])

        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-1, 4, 1],
            x_length=6.5,
            y_length=4.5,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(LEFT * 0.15 + DOWN * 0.15)
        al = axes.get_axis_labels(x_label="x", y_label="y")
        cup_up = axes.plot(lambda x: 0.35 * x**2, x_range=[-2.8, 2.8], color=BLUE, stroke_width=3)
        lbl = Text("a > 0 → opens up", font_size=26, color=BLUE).to_edge(DOWN, buff=0.3)
        self.play(Create(axes), Write(al), run_time=2.0)
        self.play(Create(cup_up), FadeIn(lbl, shift=UP * 0.1), run_time=2.0)
        self.wait(d[1] - 4.0)
        self.play(FadeOut(lbl), run_time=S["1"])

        cup_dn = axes.plot(lambda x: -0.35 * x**2 + 3.2, x_range=[-2.8, 2.8], color=RED, stroke_width=3)
        self.play(ReplacementTransform(cup_up, cup_dn), run_time=1.8)
        lbl2 = Text("a < 0 → opens down", font_size=26, color=RED).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(lbl2, shift=UP * 0.1), run_time=1.0)
        self.wait(d[2] - 2.8)
        self.play(FadeOut(lbl2), run_time=S["2"])

        bend = Text("x squared grows faster as |x| grows", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(bend, shift=UP * 0.1), run_time=1.2)
        self.play(Indicate(cup_dn, scale_factor=1.02), run_time=1.5)
        self.wait(d[3] - 2.7)
        self.play(FadeOut(bend), run_time=S["3"])

        dots = VGroup(
            *[
                Dot(axes.c2p(x, -0.35 * x**2 + 3.2), radius=0.05, color=YELLOW)
                for x in [-2.5, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 2.5]
            ]
        )
        self.play(LaggedStart(*[GrowFromCenter(dot) for dot in dots], lag_ratio=0.08), run_time=2.2)
        self.wait(d[4] - 2.2)
        self.play(FadeOut(dots), run_time=S["4"])

        vtx = Dot(axes.c2p(0, 3.2), color=GREEN, radius=0.12)
        vtxt = Text("Vertex — turning point", font_size=26, color=GREEN).to_edge(DOWN, buff=0.3)
        self.play(GrowFromCenter(vtx), FadeIn(vtxt, shift=UP * 0.1), run_time=1.5)
        self.wait(d[5] - 1.5)
        self.play(FadeOut(vtxt), run_time=S["5"])

        axis_line = DashedLine(axes.c2p(0, -0.5), axes.c2p(0, 4.2), color=GREY_A, stroke_width=2)
        ax_txt = Text("Axis of symmetry", font_size=26, color=GREY_A).to_edge(DOWN, buff=0.3)
        self.play(Create(axis_line), FadeIn(ax_txt, shift=UP * 0.1), run_time=1.2)
        self.wait(d[6] - 1.2)
        self.play(FadeOut(ax_txt), run_time=S["6"])

        wide = axes.plot(lambda x: -0.15 * x**2 + 3.2, x_range=[-2.9, 2.9], color=ORANGE, stroke_width=3)
        self.play(ReplacementTransform(cup_dn, wide), run_time=1.8)
        st = Text("|a| smaller → wider cup", font_size=26, color=ORANGE).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(st, shift=UP * 0.1), run_time=1.2)
        self.wait(d[7] - 3.0 - 1.0)
        self.play(
            FadeOut(st),
            FadeOut(wide),
            FadeOut(vtx),
            FadeOut(axis_line),
            FadeOut(axes),
            FadeOut(al),
            run_time=1.0,
        )
