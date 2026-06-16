from manim import *

class ExpressionVsEquationScene(Scene):
    D = [7.12, 11.01, 9.98, 7.8, 9.12, 8.92, 9.14, 10.1, 10.03, 9.31]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Expressions vs Equations", font_size=44, color=BLUE)
        subtitle = Text("Evaluate or Solve?", font_size=30, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Expression ---
        header = Text("What Is an Expression?", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        expr = MathTex(r"3x + 5", font_size=52, color=YELLOW)
        desc = Text("A combination of numbers, variables,\nand operations", font_size=30, color=WHITE)
        desc.next_to(expr, DOWN, buff=0.5)
        self.play(Write(header), Write(expr))
        self.play(FadeIn(desc))
        self.wait(d[1] - 2.5)
        self.play(FadeOut(header), FadeOut(expr), FadeOut(desc))

        # --- Segment 2: Evaluate at x=2 ---
        header = Text("Evaluating an Expression", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        step1 = MathTex(r"3x + 5 \quad \text{when } x = 2", font_size=40, color=WHITE)
        step2 = MathTex(r"= 3(2) + 5", font_size=40, color=YELLOW)
        step2.next_to(step1, DOWN, buff=0.4)
        step3 = MathTex(r"= 6 + 5", font_size=40, color=YELLOW)
        step3.next_to(step2, DOWN, buff=0.4)
        self.play(Write(header), Write(step1))
        self.play(Write(step2))
        self.play(Write(step3))
        self.wait(d[2] - 3)

        # --- Segment 3: Get 11 ---
        result = MathTex(r"= 11", font_size=52, color=GREEN)
        result.next_to(step3, DOWN, buff=0.4)
        note = Text("We got a VALUE", font_size=30, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(Write(result), Write(note))
        self.wait(d[3] - 2)
        self.play(FadeOut(header), FadeOut(step1), FadeOut(step2), FadeOut(step3), FadeOut(result), FadeOut(note))

        # --- Segment 4: Equation ---
        header = Text("What Is an Equation?", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        eq = MathTex(r"3x + 5 = 20", font_size=52, color=YELLOW)
        desc = Text("An expression SET EQUAL to something", font_size=30, color=WHITE)
        desc.next_to(eq, DOWN, buff=0.5)
        note2 = Text("Has an equals sign!", font_size=28, color=YELLOW)
        note2.next_to(desc, DOWN, buff=0.4)
        self.play(Write(header), Write(eq))
        self.play(FadeIn(desc))
        self.play(FadeIn(note2))
        self.wait(d[4] - 3)
        self.play(FadeOut(header), FadeOut(eq), FadeOut(desc), FadeOut(note2))

        # --- Segment 5: Solve - subtract 5 ---
        header = Text("Solving the Equation", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        s1 = MathTex(r"3x + 5 = 20", font_size=42, color=WHITE)
        s2 = MathTex(r"3x + 5 - 5 = 20 - 5", font_size=38, color=YELLOW)
        s2.next_to(s1, DOWN, buff=0.4)
        s3 = MathTex(r"3x = 15", font_size=42, color=YELLOW)
        s3.next_to(s2, DOWN, buff=0.4)
        self.play(Write(header), Write(s1))
        self.play(Write(s2))
        self.play(Write(s3))
        self.wait(d[5] - 3)

        # --- Segment 6: Divide by 3 ---
        s4 = MathTex(r"\frac{3x}{3} = \frac{15}{3}", font_size=38, color=YELLOW)
        s4.next_to(s3, DOWN, buff=0.4)
        self.play(Write(s4))
        self.wait(d[6] - 1.5)

        # --- Segment 7: x = 5 ---
        s5 = MathTex(r"x = 5", font_size=52, color=GREEN)
        s5.next_to(s4, DOWN, buff=0.4)
        note = Text("We found a SOLUTION", font_size=30, color=GREEN).to_edge(DOWN, buff=0.3)
        self.play(Write(s5), Write(note))
        self.wait(d[7] - 2)
        self.play(FadeOut(header), FadeOut(s1), FadeOut(s2), FadeOut(s3), FadeOut(s4), FadeOut(s5), FadeOut(note))

        # --- Segment 8: Key difference ---
        header = Text("The Key Difference", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        col1_h = Text("Expression", font_size=32, color=YELLOW).move_to(LEFT * 3 + UP * 1)
        col1_items = VGroup(
            Text("No equals sign", font_size=26, color=WHITE),
            Text("You EVALUATE it", font_size=26, color=WHITE),
            Text("You get a VALUE", font_size=26, color=GREEN),
        ).arrange(DOWN, buff=0.3).next_to(col1_h, DOWN, buff=0.4)
        col2_h = Text("Equation", font_size=32, color=GREEN).move_to(RIGHT * 3 + UP * 1)
        col2_items = VGroup(
            Text("Has an equals sign", font_size=26, color=WHITE),
            Text("You SOLVE it", font_size=26, color=WHITE),
            Text("You get a SOLUTION", font_size=26, color=YELLOW),
        ).arrange(DOWN, buff=0.3).next_to(col2_h, DOWN, buff=0.4)
        divider = DashedLine(UP * 1.5, DOWN * 1.5, color=GREY)
        self.play(Write(header))
        self.play(FadeIn(col1_h), FadeIn(col2_h), Create(divider))
        self.play(FadeIn(col1_items), FadeIn(col2_items))
        self.wait(d[8] - 3)
        self.play(FadeOut(header), FadeOut(col1_h), FadeOut(col1_items), FadeOut(col2_h), FadeOut(col2_items), FadeOut(divider))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("Expressions produce values\nEquations produce solutions", font_size=36, color=GOLD)
        sub = Text("The equals sign makes all the difference", font_size=28, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
