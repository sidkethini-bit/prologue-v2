from manim import *


class TrigDerivatives269Scene(Scene):
    D = [6.19, 6.41, 7.20, 7.06, 7.47, 7.39, 7.51, 7.01, 6.84, 6.91]

    def construct(self):
        d = self.D

        title = Text("Trig functions: slope of the tangent line", font_size=34, weight=BOLD).to_edge(UP)
        sub = Text("The derivative at a point is the tangent line’s slope right there", font_size=24).shift(UP * 2.05)
        self.play(Write(title), run_time=0.55)
        self.play(FadeIn(sub), run_time=0.65)
        self.wait(d[0] - 0.55 - 0.65)

        self.play(FadeOut(sub), title.animate.scale(0.72).to_edge(UP), run_time=0.55)
        axes = Axes(
            x_range=[-3.3, 3.3, 1],
            y_range=[-1.35, 1.35, 1],
            x_length=5.8,
            y_length=2.4,
            axis_config={"include_numbers": False, "color": GREY_B},
        ).shift(DOWN * 0.15)
        sin_g = axes.plot(np.sin, color=BLUE, stroke_width=3)
        xt = ValueTracker(-2.2)

        def sin_tan():
            x0 = xt.get_value()
            m = np.cos(x0)
            y0 = np.sin(x0)
            return axes.plot(lambda x: m * (x - x0) + y0, x_range=[x0 - 0.9, x0 + 0.9], color=RED, stroke_width=2)

        tanl = always_redraw(sin_tan)
        dt = always_redraw(
            lambda: Dot(axes.c2p(xt.get_value(), np.sin(xt.get_value())), color=YELLOW, radius=0.07)
        )
        self.play(Create(axes), Create(sin_g), run_time=0.65)
        self.add(tanl, dt)
        self.play(xt.animate.set_value(2.2), run_time=1.1, rate_func=linear)
        self.wait(d[1] - 0.55 - 0.65 - 1.1)

        rule1 = MathTex(r"\frac{d}{dx}\sin x=\cos x", font_size=34).shift(UP * 1.05)
        self.play(Write(rule1), run_time=0.65)
        self.wait(d[2] - 0.65)

        self.play(FadeOut(rule1), FadeOut(tanl), FadeOut(dt), FadeOut(sin_g), run_time=0.5)
        cos_g = axes.plot(np.cos, color=BLUE, stroke_width=3)
        xt2 = ValueTracker(-2.2)

        def cos_tan():
            x0 = xt2.get_value()
            m = -np.sin(x0)
            y0 = np.cos(x0)
            return axes.plot(lambda x: m * (x - x0) + y0, x_range=[x0 - 0.9, x0 + 0.9], color=RED, stroke_width=2)

        tan2 = always_redraw(cos_tan)
        dt2 = always_redraw(
            lambda: Dot(axes.c2p(xt2.get_value(), np.cos(xt2.get_value())), color=YELLOW, radius=0.07)
        )
        self.play(Create(cos_g), run_time=0.55)
        self.add(tan2, dt2)
        self.play(xt2.animate.set_value(2.2), run_time=1.1, rate_func=linear)
        rule2 = MathTex(r"\frac{d}{dx}\cos x=-\sin x", font_size=34).shift(UP * 1.05)
        self.play(Write(rule2), run_time=0.65)
        self.wait(d[3] - 0.5 - 0.55 - 1.1 - 0.65)

        self.play(FadeOut(rule2), run_time=0.5)
        peak = Text("At peaks of cosine, the tangent slope hits zero", font_size=24).shift(UP * 1.0)
        self.play(FadeIn(peak), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.65)

        self.play(FadeOut(peak), FadeOut(tan2), FadeOut(dt2), FadeOut(cos_g), run_time=0.5)
        ax2 = Axes(
            x_range=[-1.25, 1.25, 0.5],
            y_range=[-2.5, 2.5, 1],
            x_length=5.5,
            y_length=2.6,
            axis_config={"include_numbers": False, "color": GREY_B},
        ).shift(DOWN * 0.15)
        tan_g = ax2.plot(np.tan, x_range=[-1.2, 1.2], color=BLUE, stroke_width=3)
        xt3 = ValueTracker(-0.85)
        warn = Text("Tangent grows steep near vertical asymptotes", font_size=22).to_edge(DOWN).shift(UP * 0.55)

        def tan_tan():
            x0 = xt3.get_value()
            m = 1 / (np.cos(x0) ** 2)
            y0 = np.tan(x0)
            return ax2.plot(lambda x: m * (x - x0) + y0, x_range=[x0 - 0.22, x0 + 0.22], color=RED, stroke_width=2)

        tan3 = always_redraw(tan_tan)
        dt3 = always_redraw(
            lambda: Dot(ax2.c2p(xt3.get_value(), np.tan(xt3.get_value())), color=YELLOW, radius=0.07)
        )
        self.play(ReplacementTransform(axes, ax2), Create(tan_g), FadeIn(warn), run_time=0.65)
        self.add(tan3, dt3)
        self.play(xt3.animate.set_value(0.75), run_time=1.0, rate_func=linear)
        self.wait(d[5] - 0.5 - 0.65 - 1.0)

        self.play(FadeOut(warn), run_time=0.5)
        rule3 = MathTex(r"\frac{d}{dx}\tan x=\sec^2 x", font_size=32).shift(UP * 1.05)
        self.play(Write(rule3), run_time=0.65)
        self.wait(d[6] - 0.5 - 0.65)

        self.play(FadeOut(rule3), run_time=0.5)
        meter = Text("The tangent line acts as a moving slope meter on the curve", font_size=24).shift(UP * 1.05)
        self.play(FadeIn(meter), run_time=0.65)
        self.wait(d[7] - 0.5 - 0.65)

        self.play(FadeOut(meter), run_time=0.5)
        pair = Text("Each trig derivative matches another trig expression, up to sign", font_size=22).shift(UP * 1.05)
        self.play(Write(pair), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(pair), run_time=0.5)
        read = Text("Slopes along the graph echo the differentiation rules", font_size=24).shift(UP * 1.05)
        self.play(FadeIn(read), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(
            FadeOut(read),
            FadeOut(tan3),
            FadeOut(dt3),
            FadeOut(tan_g),
            FadeOut(ax2),
            FadeOut(title),
            run_time=0.65,
        )
        self.wait(0.5)
