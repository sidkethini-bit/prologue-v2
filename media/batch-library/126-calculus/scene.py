from manim import *


class ImproperIntegral126Scene(Scene):
    D = [7.30, 7.01, 7.23, 7.08, 7.97, 7.51, 6.29, 6.34, 6.63, 7.23]

    def construct(self):
        d = self.D

        title = Text("Improper integrals to infinity", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(title.animate.scale(0.75).to_edge(UP), run_time=0.55)
        defn = MathTex(r"\int_1^{\infty} f(x)\,dx=\lim_{b\to\infty}\int_1^b f(x)\,dx", font_size=28).shift(UP * 0.95)
        self.play(Write(defn), run_time=0.65)
        self.wait(d[1] - 0.55 - 0.65)

        self.play(FadeOut(defn), run_time=0.5)
        axes = Axes(
            x_range=[0, 10, 2],
            y_range=[0, 1.2, 0.25],
            x_length=7,
            y_length=3.4,
            axis_config={"include_numbers": True, "font_size": 20, "color": GREY_B},
        ).shift(DOWN * 0.2)
        g = axes.plot(lambda x: 1 / (x**2), x_range=[1, 9.5], color=BLUE, stroke_width=3)
        B = ValueTracker(2.0)

        def mk_area():
            b = float(np.clip(B.get_value(), 1.02, 9.2))
            return axes.get_area(g, x_range=(1, b), color=TEAL, opacity=0.35)

        area = always_redraw(mk_area)
        vline = always_redraw(
            lambda: DashedLine(
                axes.c2p(B.get_value(), 0),
                axes.c2p(B.get_value(), 1 / (B.get_value() ** 2)),
                color=YELLOW,
                stroke_width=2,
            )
        )
        lbl = MathTex(r"y=\frac{1}{x^2}", font_size=30, color=BLUE).to_corner(UR).shift(DOWN * 0.5 + LEFT * 0.3)
        self.play(Create(axes), Create(g), Write(lbl), run_time=0.65)
        self.add(area, vline)
        self.play(B.animate.set_value(8.0), run_time=1.2, rate_func=linear)
        self.wait(d[2] - 0.5 - 0.65 - 1.2)

        conv = Text("Finite limit ⇒ integral converges", font_size=26, color=GREEN).shift(DOWN * 1.5)
        self.play(FadeIn(conv), run_time=0.65)
        self.wait(d[3] - 0.65)

        self.play(FadeOut(conv), run_time=0.5)
        ex = MathTex(r"\int_1^\infty \frac{1}{x^2}\,dx = 1", font_size=32).shift(DOWN * 1.45)
        self.play(Write(ex), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.65)

        self.play(FadeOut(ex), run_time=0.5)
        bad = MathTex(r"\int_1^\infty \frac{1}{x}\,dx \ \text{diverges}", font_size=30, color=RED).shift(DOWN * 1.45)
        self.play(Write(bad), run_time=0.65)
        self.wait(d[5] - 0.5 - 0.65)

        self.play(FadeOut(bad), run_time=0.5)
        anim = Text("Sliding the upper cutoff b shows more of the tail", font_size=24).shift(UP * 1.0)
        self.play(FadeIn(anim), run_time=0.65)
        self.wait(d[6] - 0.5 - 0.65)

        self.play(FadeOut(anim), run_time=0.5)
        c2 = Text("Convergence: later slices add vanishing area", font_size=24).shift(UP * 1.0)
        self.play(Write(c2), run_time=0.65)
        self.wait(d[7] - 0.5 - 0.65)

        self.play(FadeOut(c2), run_time=0.5)
        dv = Text("Divergence: the tail keeps contributing without bound", font_size=24).shift(UP * 1.0)
        self.play(FadeIn(dv), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(dv), run_time=0.5)
        fin = Text("One limit packages the infinite endpoint cleanly", font_size=26).shift(UP * 1.0)
        self.play(Write(fin), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(FadeOut(fin), FadeOut(lbl), FadeOut(area), FadeOut(vline), FadeOut(g), FadeOut(axes), FadeOut(title), run_time=0.65)
        self.wait(0.5)
