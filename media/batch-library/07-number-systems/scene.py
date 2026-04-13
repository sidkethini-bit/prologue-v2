from manim import *

class RationalIrrationalScene(Scene):
    D = [6.96, 6.74, 5.98, 7.08, 7.06, 7.54, 7.46, 7.78, 5.18]

    def construct(self):
        d = self.D

        # seg_00
        title = Text("Rational vs Irrational Numbers", font_size=40, color=BLUE)
        self.play(Write(title), run_time=3.0)
        self.wait(d[0] - 3.0)
        self.play(FadeOut(title), run_time=0.5)

        # seg_01: "Rational numbers can be written as fractions"
        rat_label = Text("Rational Numbers", font_size=34, color=GREEN).to_edge(UP, buff=0.4)
        fracs = VGroup(
            MathTex(r"\frac{1}{2}", font_size=36),
            MathTex(r"\frac{3}{4}", font_size=36),
            MathTex(r"-\frac{2}{3}", font_size=36),
        ).arrange(RIGHT, buff=1.0)
        self.play(FadeIn(rat_label), run_time=1.5)
        self.play(Write(fracs), run_time=3.0)
        self.wait(d[1] - 4.5)

        # seg_02: "They appear as exact points."
        self.play(FadeOut(fracs), run_time=0.4)
        nline = NumberLine(x_range=[-2, 2, 0.5], length=10, include_numbers=True, font_size=22).shift(DOWN * 0.5)
        self.play(Create(nline), run_time=2.0)
        rat_points = [(0.5, GREEN), (0.75, GREEN), (-0.67, GREEN)]
        dots = VGroup()
        for val, color in rat_points:
            dot = Dot(nline.n2p(val), color=color, radius=0.08)
            lab = MathTex(str(val), font_size=20, color=color).next_to(dot, UP, buff=0.15)
            dots.add(VGroup(dot, lab))
        self.play(FadeIn(dots), run_time=2.0)
        self.wait(d[2] - 4.4)
        self.wait(0.6)

        # seg_03: "Irrational numbers can never be fractions."
        irr_label = Text("Irrational Numbers", font_size=34, color=ORANGE).to_edge(UP, buff=0.4)
        self.play(FadeOut(rat_label), FadeIn(irr_label), run_time=1.5)
        self.wait(d[3] - 1.5)
        self.wait(0.5)

        # seg_04: "√2 is irrational."
        sqrt2_val = 1.4142
        sqrt2_dot = Dot(nline.n2p(sqrt2_val), color=ORANGE, radius=0.08)
        sqrt2_lab = MathTex(r"\sqrt{2}", font_size=24, color=ORANGE).next_to(sqrt2_dot, DOWN, buff=0.15)
        decimal = MathTex(r"1.41421356\ldots", font_size=24, color=ORANGE).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(sqrt2_dot), Write(sqrt2_lab), run_time=2.5)
        self.play(Write(decimal), run_time=2.5)
        self.wait(d[4] - 5.0)

        # seg_05: "Pi is irrational."
        self.play(FadeOut(decimal), run_time=0.3)
        pi_pos = min(3.14159 / 2, 1.8)
        pi_dot = Dot(nline.n2p(pi_pos), color=RED, radius=0.08)
        pi_lab = MathTex(r"\pi", font_size=24, color=RED).next_to(pi_dot, DOWN, buff=0.15)
        pi_dec = MathTex(r"3.14159265\ldots", font_size=24, color=RED).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(pi_dot), Write(pi_lab), run_time=2.5)
        self.play(Write(pi_dec), run_time=2.5)
        self.wait(d[5] - 5.3)
        self.wait(0.8)

        # seg_06: "Zoom in between 1 and 2."
        self.play(FadeOut(pi_dec), FadeOut(dots), FadeOut(sqrt2_dot), FadeOut(sqrt2_lab),
                  FadeOut(pi_dot), FadeOut(pi_lab), FadeOut(irr_label), run_time=0.5)

        zoom_line = NumberLine(x_range=[1, 2, 0.1], length=10, include_numbers=True, font_size=20).shift(DOWN * 0.5)
        zoom_label = Text("Zooming in: 1 to 2", font_size=28, color=YELLOW).to_edge(UP, buff=0.4)
        self.play(Transform(nline, zoom_line), FadeIn(zoom_label), run_time=2.5)

        zoom_rats = [1.25, 1.5, 1.75]
        zoom_irrs = [1.414, 1.618, 1.732]
        for v in zoom_rats:
            self.play(FadeIn(Dot(zoom_line.n2p(v), color=GREEN, radius=0.06)), run_time=0.4)
        for v in zoom_irrs:
            self.play(FadeIn(Dot(zoom_line.n2p(v), color=ORANGE, radius=0.06)), run_time=0.4)
        self.wait(d[6] - 5.3)

        # seg_07: "Between any two rationals …"
        density = Text("They are densely interleaved", font_size=24, color=GREY_A).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(density), run_time=2.0)
        self.wait(d[7] - 2.0)
        self.wait(0.6)

        # seg_08: "Together they fill the real number line."
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        takeaway = VGroup(
            Text("Rationals + Irrationals", font_size=34, color=WHITE),
            Text("= The Real Number Line", font_size=34, color=BLUE),
        ).arrange(DOWN, buff=0.3)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.0)
        self.wait(d[8] - 2.6)
        self.play(FadeOut(takeaway), run_time=0.5)
