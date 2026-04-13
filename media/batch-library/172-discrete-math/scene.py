from manim import *


class BijectiveProofScene(Scene):
    D = [6.024, 5.304, 5.88, 5.928, 5.544, 5.328, 5.424, 5.4, 5.232, 4.612]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Bijective pairing", font_size=38, color=BLUE).to_edge(UP, buff=0.15)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        left = VGroup(*[Square(side_length=0.45, color=BLUE, stroke_width=2).shift(LEFT * 2.5 + DOWN * i * 0.65) for i in range(4)])
        right = VGroup(*[Square(side_length=0.45, color=RED, stroke_width=2).shift(RIGHT * 2.5 + DOWN * i * 0.65) for i in range(4)])
        self.play(*[GrowFromCenter(s) for s in left], *[GrowFromCenter(s) for s in right], run_time=0.55)
        e += 0.55
        self.wseg(1, e)

        e = 0.0
        ars = VGroup()
        for i in range(4):
            a = Arrow(left[i].get_right(), right[i].get_left(), buff=0.08, color=YELLOW, stroke_width=3)
            ars.add(a)
        self.play(*[GrowFromCenter(a) for a in ars], run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        self.play(Indicate(ars, scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(3, e)

        e = 0.0
        cap = Text("One partner each way: bijection", font_size=26, color=TEAL).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(cap), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        self.play(Indicate(left, scale_factor=1.05), run_time=0.55)
        self.play(Indicate(right, scale_factor=1.05), run_time=0.55)
        e += 1.1
        self.wseg(5, e)

        e = 0.0
        self.play(Indicate(ars[1], color=GREEN, scale_factor=1.08), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        self.play(Indicate(VGroup(left, right), scale_factor=1.03), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(title, scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Equal size via explicit matching", font_size=28, color=GOLD).move_to(cap)
        self.play(ReplacementTransform(cap, fin), run_time=0.5)
        e += 0.5
        self.wseg(9, e)
        self.wait(0.5)
