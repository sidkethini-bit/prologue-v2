from manim import *


class FractionDecimalPercent203Scene(Scene):
    D = [6.65, 5.55, 6.31, 5.74, 5.02, 5.81, 5.35, 6.31, 6.34, 5.57]

    def construct(self):
        d = self.D

        head = Text("Fraction, decimal, percent", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(head), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(head.animate.scale(0.75).to_edge(UP), run_time=0.5)
        bar_bg = Rectangle(width=4.0, height=0.55, color=WHITE, stroke_width=3).shift(UP * 0.5)
        bar_fill = Rectangle(width=1.0, height=0.45, color=BLUE, fill_opacity=0.7, stroke_width=0)
        bar_fill.align_to(bar_bg, LEFT).shift(RIGHT * 0.05 + UP * 0.5)
        self.play(Create(bar_bg), run_time=0.5)
        self.play(FadeIn(bar_fill), run_time=0.5)
        lab = MathTex(r"\frac{1}{4}", font_size=36).next_to(bar_bg, DOWN, buff=0.35)
        self.play(Write(lab), run_time=0.5)
        self.wait(d[1] - 2.0)

        self.play(FadeOut(lab), FadeOut(bar_fill), FadeOut(bar_bg), run_time=0.5)
        grid = VGroup()
        for i in range(4):
            sq = Square(side_length=0.55, color=WHITE, stroke_width=2, fill_opacity=0.0)
            if i == 0:
                sq.set_fill(BLUE, 0.65)
            grid.add(sq)
        grid.arrange(RIGHT, buff=0.08).shift(UP * 0.45)
        self.play(Create(grid), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.5)

        self.play(FadeOut(grid), run_time=0.5)
        nl = NumberLine(x_range=[0, 1, 0.25], length=5, include_numbers=True, font_size=24)
        nl.shift(DOWN * 0.35)
        tick = Triangle(fill_opacity=1, color=YELLOW).scale(0.12).rotate(PI)
        tick.next_to(nl.n2p(0.25), UP, buff=0.05)
        self.play(Create(nl), run_time=0.65)
        self.play(FadeIn(tick), run_time=0.5)
        self.wait(d[3] - 0.65 - 0.5 - 0.5)

        self.play(FadeOut(tick), run_time=0.5)
        dec = MathTex(r"0.25", font_size=40, color=GREEN).next_to(nl, UP, buff=0.55)
        self.play(Write(dec), run_time=0.5)
        self.wait(d[4] - 0.5 - 0.5)

        self.play(FadeOut(dec), run_time=0.5)
        pct_note = Text("Percent = per hundred", font_size=28).next_to(nl, UP, buff=0.5)
        self.play(FadeIn(pct_note), run_time=0.5)
        self.wait(d[5] - 0.5 - 0.5)

        self.play(FadeOut(pct_note), run_time=0.5)
        pct = MathTex(r"25\%", font_size=40, color=YELLOW).next_to(nl, UP, buff=0.5)
        self.play(Write(pct), run_time=0.5)
        self.wait(d[6] - 0.5 - 0.5)

        self.play(FadeOut(pct), run_time=0.5)
        link = Text("Bar, grid, and tick show the same share", font_size=26).to_edge(DOWN)
        self.play(FadeIn(link), run_time=0.5)
        self.wait(d[7] - 0.5 - 0.5)

        self.play(FadeOut(link), FadeOut(nl), run_time=0.5)
        triple = MathTex(r"\frac{3}{4} = 0.75 = 75\%", font_size=34).shift(UP * 0.2)
        self.play(Write(triple), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(triple), run_time=0.5)
        fin = Text("Same amount, different name", font_size=32, color=BLUE).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.5)
        self.wait(d[9] - 0.5 - 0.5)

        self.play(FadeOut(fin), FadeOut(head), run_time=0.5)
        self.wait(0.5)
