from manim import *

class MathInductionDominoScene(Scene):
    D = [10.46, 8.28, 3.82, 9.91, 5.81, 8.59, 9.36, 9.65, 10.22, 4.85]

    def construct(self):
        d = self.D

        # seg_00: "Mathematical induction is like dominoes …"
        title = Text("Mathematical Induction", font_size=44, color=BLUE)
        sub = Text("The Domino Principle", font_size=28, color=GREY_B).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=2.5)
        self.play(FadeIn(sub), run_time=1.5)

        dominoes = VGroup()
        for i in range(8):
            dom = Rectangle(width=0.3, height=1.2, color=WHITE, fill_color=BLUE_D, fill_opacity=0.8, stroke_width=1)
            dom.move_to(RIGHT * (i * 0.8 - 2.8) + DOWN * 1.5)
            dom.rotate(0)
            dominoes.add(dom)
        self.play(FadeIn(dominoes, shift=DOWN * 0.3), run_time=2.0)
        self.wait(d[0] - 6.0)

        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # seg_01: "Step one is the base case …"
        base_label = Text("Step 1: Base Case", font_size=34, color=GREEN).to_edge(UP, buff=0.4)
        base_desc = MathTex(r"P(1) \text{ is true}", font_size=32, color=GREEN).next_to(base_label, DOWN, buff=0.25)
        self.play(FadeIn(base_label), Write(base_desc), run_time=3.0)
        self.wait(d[1] - 3.0)

        # seg_02: "Tipping the very first domino."
        self.play(dominoes[0].animate.rotate(-PI / 3, about_point=dominoes[0].get_bottom()), run_time=1.5)
        self.wait(d[2] - 1.5)
        self.wait(0.5)

        # seg_03: "Step two is the inductive step …"
        self.play(FadeOut(base_label), FadeOut(base_desc), run_time=0.4)
        ind_label = Text("Step 2: Inductive Step", font_size=34, color=YELLOW).to_edge(UP, buff=0.4)
        ind_desc = MathTex(r"P(k) \Rightarrow P(k+1)", font_size=32, color=YELLOW).next_to(ind_label, DOWN, buff=0.25)
        self.play(FadeIn(ind_label), Write(ind_desc), run_time=3.0)
        self.wait(d[3] - 3.4)

        # seg_04: "Any domino knocks over the next one."
        for i in range(1, 8):
            self.play(dominoes[i].animate.rotate(-PI / 3, about_point=dominoes[i].get_bottom()), run_time=0.5)
        self.wait(d[4] - 3.5)

        # transition
        self.wait(0.8)

        # seg_05: "Let's see it in action …"
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        example_title = Text("Example", font_size=36, color=BLUE).to_edge(UP, buff=0.4)
        formula = MathTex(r"1 + 2 + \cdots + n = \frac{n(n+1)}{2}", font_size=38, color=WHITE)
        self.play(FadeIn(example_title), Write(formula), run_time=3.5)
        self.wait(d[5] - 4.1)

        # seg_06: "Base case: n=1 …"
        self.play(formula.animate.shift(UP * 0.8), run_time=0.5)
        base_check = VGroup(
            MathTex(r"n = 1:", font_size=30, color=GREEN),
            MathTex(r"\text{Sum} = 1", font_size=30),
            MathTex(r"\frac{1 \cdot 2}{2} = 1 \;\checkmark", font_size=30, color=GREEN),
        ).arrange(RIGHT, buff=0.4).next_to(formula, DOWN, buff=0.6)
        self.play(Write(base_check), run_time=4.0)
        self.wait(d[6] - 4.5)

        # seg_07: "Inductive step: assume for k …"
        assume = MathTex(
            r"\text{Assume: } 1 + \cdots + k = \frac{k(k+1)}{2}",
            font_size=28, color=YELLOW
        ).next_to(base_check, DOWN, buff=0.5)
        then_line = MathTex(
            r"\text{Then: } \frac{k(k+1)}{2} + (k+1)",
            font_size=28, color=YELLOW
        ).next_to(assume, DOWN, buff=0.3)
        self.play(Write(assume), run_time=3.5)
        self.play(Write(then_line), run_time=3.0)
        self.wait(d[7] - 6.5)

        # seg_08: "Simplifying … matches the formula."
        result = MathTex(
            r"= \frac{(k+1)(k+2)}{2} \;\checkmark",
            font_size=30, color=GREEN
        ).next_to(then_line, DOWN, buff=0.3)
        self.play(Write(result), run_time=3.0)

        done_label = Text("All dominoes fall!", font_size=28, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(done_label, shift=UP * 0.3), run_time=2.0)
        self.wait(d[8] - 5.0)

        # transition
        self.wait(0.6)

        # seg_09: "Induction gives us infinite certainty …"
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        takeaway = Text("Infinite certainty from two finite steps", font_size=32, color=BLUE)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.0)
        self.wait(d[9] - 2.6)

        self.play(FadeOut(takeaway), run_time=0.5)
        self.wait(0.3)
