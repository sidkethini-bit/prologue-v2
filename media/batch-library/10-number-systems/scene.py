from manim import *

class ScientificNotationScene(Scene):
    D = [5.90, 6.96, 5.04, 5.59, 5.54, 8.02, 7.34, 6.00]

    def construct(self):
        d = self.D

        title = Text("Scientific Notation", font_size=48, color=BLUE)
        self.play(Write(title), run_time=2.5)
        self.wait(d[0] - 2.5)
        self.play(FadeOut(title), run_time=0.5)

        # seg_01: "A value between 1 and 10 times a power of 10."
        formula = MathTex(r"a \times 10^n", font_size=48, color=YELLOW)
        constraint = MathTex(r"1 \leq a < 10", font_size=30, color=GREY_B).next_to(formula, DOWN, buff=0.3)
        self.play(Write(formula), run_time=2.5)
        self.play(FadeIn(constraint), run_time=1.5)
        self.wait(d[1] - 4.0)
        self.wait(0.6)

        # seg_02: "300 = 3 × 10^2"
        self.play(FadeOut(formula), FadeOut(constraint), run_time=0.4)
        ex1 = MathTex(r"300 = 3 \times 10^2", font_size=40, color=GREEN)
        self.play(Write(ex1), run_time=2.5)
        self.wait(d[2] - 2.9)

        # seg_03: "Distance to Sun: 1.5 × 10^8 km"
        ex2 = MathTex(r"150{,}000{,}000 \text{ km} = 1.5 \times 10^8", font_size=32, color=ORANGE).next_to(ex1, DOWN, buff=0.6)
        sun_icon = Circle(radius=0.3, color=YELLOW, fill_opacity=0.8).to_edge(RIGHT, buff=1).shift(UP * 1)
        self.play(Write(ex2), FadeIn(sun_icon), run_time=3.0)
        self.wait(d[3] - 3.0)

        # seg_04: "An atom: 1 × 10^-10 m"
        ex3 = MathTex(r"0.0000000001 \text{ m} = 1 \times 10^{-10}", font_size=32, color=BLUE_C).next_to(ex2, DOWN, buff=0.6)
        atom_icon = Circle(radius=0.15, color=BLUE_C, fill_opacity=0.6).to_edge(RIGHT, buff=1.5).shift(DOWN * 1)
        self.play(Write(ex3), FadeIn(atom_icon), run_time=3.0)
        self.wait(d[4] - 3.0)
        self.wait(0.8)

        # seg_05: "Positive = big, negative = tiny."
        self.play(FadeOut(ex1), FadeOut(ex2), FadeOut(ex3), FadeOut(sun_icon), FadeOut(atom_icon), run_time=0.5)
        scale_line = NumberLine(x_range=[-10, 10, 5], length=10, include_numbers=True, font_size=20,
                                label_direction=DOWN).shift(DOWN * 0.5)
        scale_label = Text("Exponent Scale", font_size=28, color=YELLOW).to_edge(UP, buff=0.4)
        big_label = Text("BIG →", font_size=22, color=GREEN).next_to(scale_line, UP, buff=0.3).shift(RIGHT * 3)
        small_label = Text("← tiny", font_size=22, color=RED).next_to(scale_line, UP, buff=0.3).shift(LEFT * 3)
        self.play(Create(scale_line), FadeIn(scale_label), FadeIn(big_label), FadeIn(small_label), run_time=3.0)
        self.wait(d[5] - 3.5)
        self.wait(0.6)

        # seg_06: "Zoom from atoms to galaxies."
        tracker = Dot(scale_line.n2p(-10), color=YELLOW, radius=0.1)
        self.play(FadeIn(tracker), run_time=0.5)
        scales = [
            (-10, "Atom"), (-3, "Cell"), (0, "Human"), (6, "Earth"), (8, "Sun"), (10, "Galaxy")
        ]
        for val, name in scales:
            lab = Text(name, font_size=18, color=GREY_A).next_to(scale_line.n2p(val), DOWN, buff=0.5)
            self.play(tracker.animate.move_to(scale_line.n2p(val)), FadeIn(lab), run_time=0.8)
        self.wait(d[6] - 5.3)

        # seg_07: takeaway
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        takeaway = Text("One format for the entire universe", font_size=32, color=BLUE)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.0)
        self.wait(d[7] - 2.6)
        self.play(FadeOut(takeaway), run_time=0.5)
