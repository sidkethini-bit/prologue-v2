from manim import *


class FundamentalTheorem119Scene(Scene):
    D = [6.51, 7.47, 6.58, 6.82, 7.13, 6.10, 6.82, 7.42, 6.87, 6.72]

    def construct(self):
        d = self.D
        title = Text("Fundamental Theorem of Calculus", font_size=36, weight=BOLD).to_edge(UP)

        axes = Axes(
            x_range=[0, 4.5, 1],
            y_range=[0, 2.5, 1],
            x_length=8,
            y_length=3.2,
            axis_config={"include_numbers": True, "font_size": 24},
        ).shift(DOWN * 0.2 + LEFT * 0.3)

        def f(x):
            return 0.35 * (x - 1) ** 2 + 0.4

        graph = axes.plot(f, color=BLUE, x_range=[0.3, 4.2])
        a = 0.8
        x_track = ValueTracker(2.2)

        def area_region():
            x_end = x_track.get_value()
            return axes.get_area(graph, x_range=(a, x_end), color=BLUE, opacity=0.45)

        region = always_redraw(area_region)
        vert = always_redraw(
            lambda: DashedLine(
                axes.c2p(x_track.get_value(), 0),
                axes.c2p(x_track.get_value(), f(x_track.get_value())),
                color=YELLOW,
            )
        )

        a_tex = MathTex(r"a", font_size=30).next_to(axes.c2p(a, 0), DOWN, buff=0.12)
        x_tex = MathTex(r"x", font_size=30, color=YELLOW)
        x_tex.add_updater(lambda m: m.next_to(axes.c2p(x_track.get_value(), 0), DOWN, buff=0.12))

        Adef = MathTex(r"A(x)=\int_a^x f(t)\,dt", font_size=32).to_edge(DOWN, buff=0.45)
        ftc = MathTex(r"A'(x)=f(x)", font_size=36, color=GREEN).next_to(Adef, UP, buff=0.2)
        anti = MathTex(r"F(x)\ \text{antiderivative}", font_size=30).next_to(ftc, UP, buff=0.2)

        self.play(Write(title), run_time=0.5)
        self.play(Write(Adef), run_time=0.5)
        self.wait(max(0, d[0] - 1.0))

        self.play(Create(axes), run_time=0.5)
        self.play(Create(graph), run_time=0.5)
        self.wait(max(0, d[1] - 1.0))

        self.play(FadeIn(region), Write(a_tex), FadeIn(vert), FadeIn(x_tex), run_time=0.5)
        self.play(x_track.animate.set_value(3.4), run_time=1.2)
        self.wait(max(0, d[2] - 1.7))

        self.play(x_track.animate.set_value(1.6), run_time=1.0)
        self.wait(max(0, d[3] - 1.5))

        self.play(Write(ftc), run_time=0.5)
        self.play(Indicate(ftc, scale_factor=1.05), run_time=0.5)
        self.wait(max(0, d[4] - 1.0))

        slope_note = Text("Slope of accumulation equals height", font_size=26).next_to(axes, RIGHT, buff=0.2)
        self.play(Write(slope_note), run_time=0.5)
        self.wait(max(0, d[5] - 0.5))

        self.play(FadeOut(slope_note), run_time=0.5)
        self.play(Write(anti), run_time=0.5)
        self.wait(max(0, d[6] - 1.0))

        self.play(Indicate(Adef, scale_factor=1.03), Indicate(anti, scale_factor=1.03), run_time=0.5)
        self.wait(max(0, d[7] - 0.5))

        bridge = Text("Area function and antiderivative align", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.15)
        self.play(Write(bridge), run_time=0.5)
        self.wait(max(0, d[8] - 0.5))

        self.wait(max(0, d[9] - 2.0))
        x_tex.clear_updaters()
        self.play(
            FadeOut(
                VGroup(title, axes, graph, region, a_tex, vert, x_tex, Adef, ftc, anti, bridge)
            ),
            run_time=0.5,
        )
        self.wait(0.5)
