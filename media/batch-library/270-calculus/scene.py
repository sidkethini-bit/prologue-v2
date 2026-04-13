from manim import *


class InverseTrigDeriv270Scene(Scene):
    D = [7.25, 7.30, 6.94, 7.35, 7.25, 7.39, 7.39, 7.83, 7.25, 7.32]

    def construct(self):
        d = self.D

        title = Text("Inverse trig functions and their slopes", font_size=34, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(title.animate.scale(0.72).to_edge(UP), run_time=0.55)
        dom = MathTex(r"\arcsin x,\ \arccos x:\ x\in[-1,1]", font_size=30).shift(UP * 0.95)
        self.play(Write(dom), run_time=0.65)
        self.wait(d[1] - 0.55 - 0.65)

        self.play(FadeOut(dom), run_time=0.5)
        ax1 = Axes(
            x_range=[-1.2, 1.2, 0.5],
            y_range=[-1.8, 1.8, 0.5],
            x_length=5.2,
            y_length=3.0,
            axis_config={"include_numbers": False, "color": GREY_B},
        ).shift(DOWN * 0.2)
        asin = ax1.plot(np.arcsin, x_range=[-1, 1], color=BLUE, stroke_width=3)
        xv = ValueTracker(-0.65)

        def asin_tan():
            x0 = float(np.clip(xv.get_value(), -0.999, 0.999))
            m = 1 / np.sqrt(1 - x0**2)
            y0 = np.arcsin(x0)
            return ax1.plot(lambda x: m * (x - x0) + y0, x_range=[x0 - 0.35, x0 + 0.35], color=RED, stroke_width=2)

        t1 = always_redraw(asin_tan)
        d1 = always_redraw(lambda: Dot(ax1.c2p(xv.get_value(), np.arcsin(np.clip(xv.get_value(), -0.999, 0.999))), color=YELLOW, radius=0.07))
        r1 = MathTex(r"\frac{d}{dx}\arcsin x=\frac{1}{\sqrt{1-x^2}}", font_size=26).to_corner(UR).shift(DOWN * 0.6 + LEFT * 0.2)
        self.play(Create(ax1), Create(asin), Write(r1), run_time=0.65)
        self.add(t1, d1)
        self.play(xv.animate.set_value(0.92), run_time=1.0, rate_func=linear)
        self.wait(d[2] - 0.5 - 0.65 - 1.0)

        self.play(FadeOut(t1), FadeOut(d1), FadeOut(r1), FadeOut(asin), run_time=0.5)
        acos = ax1.plot(np.arccos, x_range=[-1, 1], color=BLUE, stroke_width=3)
        xv2 = ValueTracker(-0.65)

        def acos_tan():
            x0 = float(np.clip(xv2.get_value(), -0.999, 0.999))
            m = -1 / np.sqrt(1 - x0**2)
            y0 = np.arccos(x0)
            return ax1.plot(lambda x: m * (x - x0) + y0, x_range=[x0 - 0.35, x0 + 0.35], color=RED, stroke_width=2)

        t2 = always_redraw(acos_tan)
        d2 = always_redraw(
            lambda: Dot(
                ax1.c2p(xv2.get_value(), np.arccos(np.clip(xv2.get_value(), -0.999, 0.999))),
                color=YELLOW,
                radius=0.07,
            )
        )
        r2 = MathTex(r"\frac{d}{dx}\arccos x=-\frac{1}{\sqrt{1-x^2}}", font_size=26).to_corner(UR).shift(DOWN * 0.6 + LEFT * 0.2)
        self.play(Create(acos), Write(r2), run_time=0.65)
        self.add(t2, d2)
        self.play(xv2.animate.set_value(0.92), run_time=1.0, rate_func=linear)
        self.wait(d[3] - 0.5 - 0.65 - 1.0)

        self.play(FadeOut(t2), FadeOut(d2), FadeOut(r2), FadeOut(acos), run_time=0.5)
        r_at = MathTex(r"\frac{d}{dx}\arctan x=\frac{1}{1+x^2},\quad x\in\mathbb{R}", font_size=28).shift(UP * 0.95)
        self.play(Write(r_at), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.65)

        self.play(FadeOut(r_at), run_time=0.5)
        ax2 = Axes(
            x_range=[-3.5, 3.5, 1],
            y_range=[-1.55, 1.55, 0.5],
            x_length=6,
            y_length=2.8,
            axis_config={"include_numbers": False, "color": GREY_B},
        ).shift(DOWN * 0.2)
        atan = ax2.plot(np.arctan, color=BLUE, stroke_width=3)
        xv3 = ValueTracker(-2.0)

        def atan_tan():
            x0 = xv3.get_value()
            m = 1 / (1 + x0**2)
            y0 = np.arctan(x0)
            return ax2.plot(lambda x: m * (x - x0) + y0, x_range=[x0 - 0.9, x0 + 0.9], color=RED, stroke_width=2)

        t3 = always_redraw(atan_tan)
        d3 = always_redraw(lambda: Dot(ax2.c2p(xv3.get_value(), np.arctan(xv3.get_value())), color=YELLOW, radius=0.07))
        self.play(ReplacementTransform(ax1, ax2), Create(atan), run_time=0.65)
        self.add(t3, d3)
        self.play(xv3.animate.set_value(2.0), run_time=1.0, rate_func=linear)
        self.wait(d[5] - 0.5 - 0.65 - 1.0)

        bell = Text("Derivative largest at x equals zero, tapers like a bell as x grows", font_size=22).shift(UP * 1.05)
        self.play(FadeIn(bell), run_time=0.65)
        self.wait(d[6] - 0.65)

        self.play(FadeOut(bell), run_time=0.5)
        inv = Text("Steepness on the inverse graph pairs with flat regions on sine or cosine", font_size=22).shift(UP * 1.05)
        self.play(Write(inv), run_time=0.65)
        self.wait(d[7] - 0.5 - 0.65)

        self.play(FadeOut(inv), run_time=0.5)
        asym = Text("Horizontal asymptotes of arctangent echo angles approaching plus or minus ninety degrees", font_size=20).shift(UP * 1.0)
        self.play(FadeIn(asym), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(asym), run_time=0.5)
        fin = Text("Graphical slopes reinforce domains and the chain rule on compositions", font_size=22).shift(UP * 1.05)
        self.play(Write(fin), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(FadeOut(fin), FadeOut(t3), FadeOut(d3), FadeOut(atan), FadeOut(ax2), FadeOut(title), run_time=0.65)
        self.wait(0.5)
