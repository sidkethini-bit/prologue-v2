from manim import *


class IntegerNumberLine205Scene(Scene):
    D = [5.86, 6.34, 6.31, 5.83, 6.29, 6.07, 6.55, 6.39, 6.58, 6.22]

    def construct(self):
        d = self.D

        title = Text("Integer operations", font_size=40, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(title.animate.scale(0.7).to_edge(UP), run_time=0.5)
        nl = NumberLine(
            x_range=[-5, 5, 1],
            length=9,
            include_tip=True,
            include_numbers=True,
            font_size=28,
        ).shift(DOWN * 0.4)
        self.play(Create(nl), run_time=0.65)
        zlab = Text("Zero in the center", font_size=26, color=YELLOW).next_to(nl, UP, buff=0.45)
        self.play(FadeIn(zlab), run_time=0.5)
        self.wait(d[1] - 0.65 - 0.5 - 0.5)

        self.play(FadeOut(zlab), run_time=0.5)
        a1 = Arrow(
            start=nl.n2p(0),
            end=nl.n2p(3),
            buff=0,
            color=GREEN,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.12,
        )
        self.play(GrowFromCenter(a1), run_time=0.65)
        p3 = Text("+3 to the right", font_size=28, color=GREEN).next_to(a1, UP, buff=0.15)
        self.play(FadeIn(p3), run_time=0.5)
        self.wait(d[2] - 0.65 - 0.5 - 0.5)

        self.play(FadeOut(a1), FadeOut(p3), run_time=0.5)
        a2 = Arrow(
            start=nl.n2p(0),
            end=nl.n2p(-2),
            buff=0,
            color=RED,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.12,
        )
        self.play(GrowFromCenter(a2), run_time=0.65)
        m2 = Text("+(-2) to the left", font_size=28, color=RED).next_to(a2, UP, buff=0.15)
        self.play(FadeIn(m2), run_time=0.5)
        self.wait(d[3] - 0.65 - 0.5 - 0.5)

        self.play(FadeOut(a2), FadeOut(m2), run_time=0.5)
        a3 = Arrow(
            start=nl.n2p(0),
            end=nl.n2p(-4),
            buff=0,
            color=ORANGE,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.12,
        )
        self.play(GrowFromCenter(a3), run_time=0.65)
        sub = Text("Subtract +4  same as  add -4", font_size=26).next_to(a3, UP, buff=0.2)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(d[4] - 0.65 - 0.5 - 0.5)

        self.play(FadeOut(a3), FadeOut(sub), run_time=0.5)
        mag = Text("Length = magnitude, direction = sign", font_size=28).shift(UP * 0.9)
        self.play(FadeIn(mag), run_time=0.5)
        self.wait(d[5] - 0.5 - 0.5)

        self.play(FadeOut(mag), run_time=0.5)
        chain = MathTex(r"1 + 3 - 5 = -1", font_size=36).shift(UP * 0.85)
        self.play(Write(chain), run_time=0.65)
        b1 = Arrow(nl.n2p(1), nl.n2p(4), buff=0, color=GREEN, stroke_width=5, max_tip_length_to_length_ratio=0.1)
        b2 = Arrow(nl.n2p(4), nl.n2p(-1), buff=0, color=RED, stroke_width=5, max_tip_length_to_length_ratio=0.1)
        self.play(GrowFromCenter(b1), run_time=0.5)
        self.play(GrowFromCenter(b2), run_time=0.5)
        self.wait(d[6] - 0.65 - 0.5 - 0.5 - 0.5)

        self.play(FadeOut(b1), FadeOut(b2), FadeOut(chain), run_time=0.5)
        canc = Text("Opposite moves can cancel toward zero", font_size=28).shift(UP * 0.85)
        self.play(FadeIn(canc), run_time=0.5)
        self.wait(d[7] - 0.5 - 0.5)

        self.play(FadeOut(canc), run_time=0.5)
        absn = MathTex(r"|-3| = |3| = 3", font_size=36).shift(UP * 0.85)
        self.play(Write(absn), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(absn), run_time=0.5)
        fin = Text("The number line keeps every step visible", font_size=30, color=BLUE).shift(UP * 0.85)
        self.play(FadeIn(fin), run_time=0.5)
        self.wait(d[9] - 0.5 - 0.5)

        self.play(FadeOut(fin), FadeOut(nl), FadeOut(title), run_time=0.5)
        self.wait(0.5)
