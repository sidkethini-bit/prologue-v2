from manim import *


class ParametricTrace124Scene(Scene):
    D = [8.07, 7.78, 8.59, 6.63, 5.76, 6.51, 7.73, 6.65, 6.46, 7.87]

    def construct(self):
        d = self.D

        title = Text("Parametric curves: x(t) and y(t)", font_size=36, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(title.animate.scale(0.72).to_edge(UP), run_time=0.55)
        xy = MathTex(r"x(t)=\cos t,\quad y(t)=\sin t", font_size=34).shift(UP * 1.05)
        self.play(Write(xy), run_time=0.65)
        self.wait(d[1] - 0.55 - 0.65)

        axes = Axes(
            x_range=[-1.6, 1.6, 0.5],
            y_range=[-1.6, 1.6, 0.5],
            x_length=4.2,
            y_length=4.2,
            axis_config={"include_numbers": False, "color": GREY_B},
        ).shift(DOWN * 0.35)
        t_tr = ValueTracker(0)

        def trace():
            return ParametricFunction(
                lambda u: axes.c2p(np.cos(u), np.sin(u)),
                t_range=[0, max(t_tr.get_value(), 0.02)],
                color=YELLOW,
                stroke_width=3,
            )

        tr = always_redraw(trace)
        dot = always_redraw(
            lambda: Dot(
                axes.c2p(np.cos(t_tr.get_value()), np.sin(t_tr.get_value())),
                color=GREEN,
                radius=0.08,
            )
        )
        self.play(FadeOut(xy), run_time=0.5)
        self.play(Create(axes), run_time=0.65)
        self.add(tr, dot)
        self.play(t_tr.animate.set_value(TAU), run_time=1.2, rate_func=linear)
        self.wait(d[2] - 0.5 - 0.65 - 1.2)

        wave = MathTex(r"x(t),\ y(t)\ \text{as waves in }t", font_size=28).to_edge(DOWN).shift(UP * 0.5)
        self.play(Write(wave), run_time=0.65)
        self.wait(d[3] - 0.65)

        self.play(Indicate(tr, scale_factor=1.02), run_time=0.65)
        self.wait(d[4] - 0.65)

        self.play(FadeOut(wave), run_time=0.5)
        plane = Text("The xy trace is the path as t sweeps its interval", font_size=26).to_edge(DOWN).shift(UP * 0.55)
        self.play(FadeIn(plane), run_time=0.65)
        self.wait(d[5] - 0.5 - 0.65)

        self.play(FadeOut(plane), run_time=0.5)
        split = Text("Components can be simple even when y is not a function of x", font_size=24).shift(DOWN * 1.35)
        self.play(Write(split), run_time=0.65)
        self.wait(d[6] - 0.5 - 0.65)

        self.play(FadeOut(split), run_time=0.5)
        res = Text("Rescaling t retraces the same geometric curve", font_size=26).shift(DOWN * 1.35)
        self.play(FadeIn(res), run_time=0.65)
        self.wait(d[7] - 0.5 - 0.65)

        self.play(FadeOut(res), run_time=0.5)
        phys = Text("Many motions in physics are written parametrically in time", font_size=24).shift(DOWN * 1.35)
        self.play(Write(phys), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(phys), run_time=0.5)
        link = Text("Simultaneous x(t) and y(t) link formulas to the visible path", font_size=24).shift(DOWN * 1.35)
        self.play(FadeIn(link), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(FadeOut(link), FadeOut(tr), FadeOut(dot), FadeOut(axes), FadeOut(title), run_time=0.65)
        self.wait(0.5)
