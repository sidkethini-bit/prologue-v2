from manim import *


class ArithmeticSequencesScene(Scene):
    D = [6.43, 12.21, 9.07, 6.74, 12.79, 8.35, 7.2, 9.4, 9.12, 9.12]

    def construct(self):
        d = self.D

        # Seg 0: Title
        title = Text("Arithmetic Sequences", font_size=44, color=BLUE)
        sub = Text("Add the same amount each time", font_size=28, color=GRAY).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=0.8)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(d[0] - 1.3)

        # Seg 1: Show the sequence 3, 5, 7, 9 with +2 arrows
        self.play(FadeOut(title), FadeOut(sub), run_time=0.4)
        nums = VGroup()
        vals = [3, 5, 7, 9]
        for i, v in enumerate(vals):
            n = MathTex(str(v), font_size=56).move_to(LEFT * 3 + RIGHT * i * 2)
            nums.add(n)
        nums.move_to(UP * 0.5)
        self.play(*[Write(n) for n in nums], run_time=0.8)
        arrows = VGroup()
        labels = VGroup()
        for i in range(3):
            a = Arrow(nums[i].get_right(), nums[i + 1].get_left(), buff=0.15, color=GREEN)
            l = MathTex("+2", font_size=28, color=GREEN).next_to(a, UP, buff=0.1)
            arrows.add(a)
            labels.add(l)
        self.play(*[Create(a) for a in arrows], *[Write(l) for l in labels], run_time=0.8)
        diff = Text("Common difference d = 2", font_size=30, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(diff), run_time=0.4)
        self.wait(d[1] - 2.4)

        # Seg 2: Highlight the constant gap
        self.play(Indicate(labels, scale_factor=1.2, color=GREEN), run_time=0.8)
        note = Text("Every gap is the same!", font_size=28).move_to(DOWN * 1.5)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(d[2] - 1.2)

        # Seg 3: General formula
        self.play(FadeOut(nums), FadeOut(arrows), FadeOut(labels), FadeOut(diff), FadeOut(note), run_time=0.4)
        form_title = Text("General Formula", font_size=34, color=YELLOW).to_edge(UP, buff=0.5)
        formula = MathTex(r"a_n", r"=", r"a_1", r"+", r"(n-1)", r"\cdot d", font_size=52)
        formula[0].set_color(BLUE)
        formula[2].set_color(ORANGE)
        formula[5].set_color(GREEN)
        self.play(FadeIn(form_title), Write(formula), run_time=1.0)
        self.wait(d[3] - 1.4)

        # Seg 4: Label each part
        brace_a1 = Brace(formula[2], DOWN, color=ORANGE)
        lbl_a1 = Text("first term", font_size=22, color=ORANGE).next_to(brace_a1, DOWN, buff=0.1)
        brace_d = Brace(formula[5], DOWN, color=GREEN)
        lbl_d = Text("step size", font_size=22, color=GREEN).next_to(brace_d, DOWN, buff=0.1)
        brace_n = Brace(formula[4], DOWN, color=WHITE)
        lbl_n = Text("jumps", font_size=22).next_to(brace_n, DOWN, buff=0.1)
        self.play(Create(brace_a1), FadeIn(lbl_a1), run_time=0.5)
        self.play(Create(brace_d), FadeIn(lbl_d), run_time=0.5)
        self.play(Create(brace_n), FadeIn(lbl_n), run_time=0.5)
        self.wait(d[4] - 1.5)

        # Seg 5: Apply formula
        self.play(FadeOut(form_title), FadeOut(brace_a1), FadeOut(lbl_a1),
                  FadeOut(brace_d), FadeOut(lbl_d), FadeOut(brace_n), FadeOut(lbl_n), run_time=0.3)
        self.play(formula.animate.scale(0.7).to_edge(UP, buff=0.4), run_time=0.4)
        ex_title = Text("Find the 10th term", font_size=30, color=TEAL).move_to(UP * 0.5)
        ex = MathTex(r"a_{10} = 3 + (10-1) \cdot 2", font_size=44).move_to(ORIGIN)
        self.play(FadeIn(ex_title), Write(ex), run_time=0.8)
        self.wait(d[5] - 1.5)

        # Seg 6: Simplify
        result = MathTex(r"= 3 + 18 = 21", font_size=44, color=GREEN).next_to(ex, DOWN, buff=0.4)
        box = SurroundingRectangle(result, color=GREEN, buff=0.12)
        self.play(Write(result), Create(box), run_time=0.8)
        self.wait(d[6] - 0.8)

        # Seg 7: Second example — decreasing
        self.play(FadeOut(ex_title), FadeOut(ex), FadeOut(result), FadeOut(box), FadeOut(formula), run_time=0.4)
        ex2_title = Text("Decreasing: 10, 7, 4, 1, ...", font_size=30, color=TEAL).to_edge(UP, buff=0.5)
        ex2 = MathTex(r"d = -3", font_size=48, color=RED).move_to(UP * 0.3)
        note2 = Text("d can be negative!", font_size=28, color=RED).next_to(ex2, DOWN, buff=0.4)
        self.play(FadeIn(ex2_title), Write(ex2), run_time=0.8)
        self.play(FadeIn(note2), run_time=0.4)
        self.wait(d[7] - 1.6)

        # Seg 8: Linear growth on number line
        self.play(FadeOut(ex2_title), FadeOut(ex2), FadeOut(note2), run_time=0.3)
        growth = Text("Growth is always linear", font_size=32).to_edge(UP, buff=0.5)
        line = NumberLine(x_range=[0, 25, 5], length=8, include_numbers=True, font_size=24).move_to(DOWN * 0.3)
        dots = VGroup(*[Dot(line.n2p(3 + 2 * i), color=YELLOW, radius=0.1) for i in range(5)])
        self.play(FadeIn(growth), Create(line), run_time=0.8)
        self.play(*[FadeIn(dot, scale=0.5) for dot in dots], run_time=0.6)
        self.wait(d[8] - 1.7)

        # Seg 9: Key takeaway
        self.play(FadeOut(growth), FadeOut(line), FadeOut(dots), run_time=0.4)
        key = Text("Key Takeaway", font_size=36, color=GOLD).move_to(UP * 0.6)
        tip = Text("Same gap every time = arithmetic sequence", font_size=30).move_to(DOWN * 0.2)
        self.play(Write(key), run_time=0.5)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(d[9] - 1.4)
        self.play(FadeOut(key), FadeOut(tip), run_time=0.5)
