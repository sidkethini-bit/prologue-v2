from manim import *


class GeneratingFunctionsScene(Scene):
    D = [6.432, 6.192, 5.88, 6.84, 6.024, 5.856, 5.736, 6.096, 5.808, 5.164]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Generating functions", font_size=38, color=BLUE).to_edge(UP, buff=0.15)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        poly = MathTex("1", "+", "2x", "+", "3x^2", font_size=40).shift(UP * 0.35)
        self.play(Write(poly), run_time=0.6)
        e += 0.6
        self.wseg(1, e)

        e = 0.0
        ax = Axes(
            x_range=[0, 3, 1],
            y_range=[0, 4, 1],
            x_length=5,
            y_length=2.4,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.85)
        self.play(Create(ax), run_time=0.55)
        bars = VGroup()
        for k, h in enumerate([1, 2, 3]):
            r = Rectangle(width=0.45, height=h * 0.55, fill_color=TEAL, fill_opacity=0.5, stroke_width=2, color=TEAL)
            corner = ax.c2p(k + 0.55, 0)
            r.move_to(corner + UP * r.height / 2)
            bars.add(r)
        self.play(*[GrowFromCenter(b) for b in bars], run_time=0.55)
        e += 1.1
        self.wseg(2, e)

        e = 0.0
        self.play(Indicate(poly[0], scale_factor=1.08), run_time=0.55)
        self.play(Indicate(poly[2], scale_factor=1.08), run_time=0.55)
        self.play(Indicate(poly[4], scale_factor=1.08), run_time=0.55)
        e += 1.65
        self.wseg(3, e)

        e = 0.0
        s2 = MathTex("(", "1+x", ")", "(", "1+x", ")", font_size=36, color=YELLOW).next_to(poly, DOWN, buff=0.55)
        self.play(Write(s2), run_time=0.6)
        e += 0.6
        self.wseg(4, e)

        e = 0.0
        self.play(Indicate(s2, scale_factor=1.04), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        cap = Text("Coefficients encode sequence terms", font_size=26, color=GREEN).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(cap), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        self.play(Indicate(bars, scale_factor=1.05), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(ax, scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Series algebra carries counting structure", font_size=24, color=GOLD).move_to(cap)
        self.play(ReplacementTransform(cap, fin), run_time=0.55)
        e += 0.55
        self.wseg(9, e)
        self.wait(0.5)
