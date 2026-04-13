from manim import *


class NumberHierarchyScene(Scene):
    D = [5.89, 5.34, 5.34, 5.95, 7.79, 4.32, 6.57, 6.29, 5.95, 7.89]

    def construct(self):
        d = self.D
        title = Text("Nested number sets", font_size=40, color=BLUE)
        title.to_edge(UP)
        sub = Text("Each layer contains the one inside", font_size=28, color=GRAY)
        sub.next_to(title, DOWN)
        self.play(Write(title), run_time=0.85)
        self.play(FadeIn(sub), run_time=0.65)
        self.wait(d[0] - 1.5)

        self.play(FadeOut(sub), run_time=0.5)
        center = ORIGIN + DOWN * 0.2
        r_nat = Rectangle(width=1.3, height=1.0, color=YELLOW, stroke_width=4).move_to(center)
        t_nat = Text("ℕ Natural", font_size=26, color=YELLOW).next_to(r_nat, UP, buff=0.15)
        self.play(Create(r_nat), Write(t_nat), run_time=0.9)
        self.wait(d[1] - 0.9 - 0.5)

        r_wh = Rectangle(width=2.2, height=1.65, color=GREEN, stroke_width=4).move_to(center)
        t_wh = Text("Whole", font_size=26, color=GREEN).next_to(r_wh, UP, buff=0.12)
        self.play(Create(r_wh), FadeIn(t_wh), run_time=0.85)
        self.wait(d[2] - 0.85)

        r_int = Rectangle(width=3.2, height=2.35, color=BLUE, stroke_width=4).move_to(center)
        t_int = Text("ℤ Integers", font_size=26, color=BLUE).next_to(r_int, UP, buff=0.1)
        self.play(Create(r_int), FadeIn(t_int), run_time=0.85)
        self.wait(d[3] - 0.85)

        r_rat = Rectangle(width=4.3, height=3.1, color=PURPLE, stroke_width=4).move_to(center)
        t_rat = Text("ℚ Rationals", font_size=26, color=PURPLE).next_to(r_rat, UP, buff=0.08)
        self.play(Create(r_rat), FadeIn(t_rat), run_time=1.0)
        self.wait(d[4] - 1.0)

        frac = MathTex(r"n = \frac{n}{1}", font_size=40).to_edge(DOWN)
        self.play(Write(frac), run_time=0.95)
        self.wait(d[5] - 0.95)

        self.play(FadeOut(frac), run_time=0.5)
        r_real = Rectangle(width=5.8, height=4.0, color=RED, stroke_width=4).move_to(center)
        t_real = Text("ℝ Real", font_size=28, color=RED).next_to(r_real, UP, buff=0.06)
        nl = NumberLine(
            x_range=[-2, 2, 1],
            length=4,
            include_numbers=True,
            font_size=20,
        ).next_to(r_real, DOWN, buff=0.35)
        self.play(Create(r_real), FadeIn(t_real), run_time=0.95)
        self.play(Create(nl), run_time=0.75)
        self.wait(d[6] - 0.95 - 0.75 - 0.5)

        self.play(FadeOut(nl), run_time=0.45)
        nest = VGroup(r_real, r_rat, r_int, r_wh, r_nat, t_real, t_rat, t_int, t_wh, t_nat)
        hi = SurroundingRectangle(nest, color=WHITE, buff=0.15)
        cap = Text("⊂ each outer set", font_size=30).to_edge(DOWN)
        self.play(Create(hi), FadeIn(cap), run_time=0.9)
        self.wait(d[7] - 0.9 - 0.45)

        self.play(FadeOut(hi), FadeOut(cap), run_time=0.5)
        flow = Text("From counting to the full line", font_size=32, color=BLUE).to_edge(DOWN)
        self.play(Write(flow), run_time=0.85)
        self.wait(d[8] - 0.85 - 0.5)

        self.play(FadeOut(flow), run_time=0.5)
        chain = Text("ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ  (and ℕ ⊂ whole numbers)", font_size=26).to_edge(DOWN)
        self.play(FadeIn(chain), run_time=1.1)
        self.wait(d[9] - 1.1 - 0.5)

        self.play(FadeOut(chain), run_time=0.5)
        self.wait(0.5)
