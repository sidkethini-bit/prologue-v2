from manim import *

class FibonacciRecursiveScene(Scene):
    D = [9.69, 9.24, 9.48, 7.39, 7.41, 7.48, 9.57, 8.97, 8.01, 9.45]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Fibonacci & Recursion", font_size=44, color=BLUE)
        subtitle = Text("Each Term Builds on the Last", font_size=28, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: What is recursion ---
        header = Text("What Is Recursion?", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        line1 = Text("Defining something in terms of itself", font_size=32, color=WHITE)
        line2 = Text("Need a base case to stop!", font_size=32, color=YELLOW)
        line2.next_to(line1, DOWN, buff=0.5)
        self.play(Write(header))
        self.play(FadeIn(line1))
        self.play(FadeIn(line2))
        self.wait(d[1] - 3)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2))

        # --- Segment 2: F(1)=1, F(2)=1 ---
        header = Text("Base Cases", font_size=40, color=GREEN).to_edge(UP, buff=0.5)
        f1 = MathTex(r"F(1) = 1", font_size=48, color=GREEN).move_to(LEFT * 2)
        f2 = MathTex(r"F(2) = 1", font_size=48, color=GREEN).move_to(RIGHT * 2)
        desc = Text("We start with these known values", font_size=28, color=WHITE).to_edge(DOWN, buff=0.5)
        self.play(Write(header))
        self.play(Write(f1), Write(f2))
        self.play(FadeIn(desc))
        self.wait(d[2] - 3)
        self.play(FadeOut(header), FadeOut(f1), FadeOut(f2), FadeOut(desc))

        # --- Segment 3: F(3)=F(1)+F(2)=2 ---
        header = Text("Building F(3)", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        formula = MathTex(r"F(3) = F(1) + F(2)", font_size=44, color=WHITE)
        result = MathTex(r"F(3) = 1 + 1 = 2", font_size=44, color=YELLOW)
        result.next_to(formula, DOWN, buff=0.5)
        self.play(Write(header), Write(formula))
        self.play(TransformFromCopy(formula, result))
        self.wait(d[3] - 3)
        self.play(FadeOut(header), FadeOut(formula), FadeOut(result))

        # --- Segment 4: Growing squares ---
        header = Text("Stacking Squares", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        sizes = [1, 1, 2, 3, 5]
        squares = VGroup()
        x_pos = -4
        for s in sizes:
            sq = Square(side_length=s * 0.5, color=BLUE, fill_opacity=0.3, fill_color=BLUE_D)
            sq.move_to(RIGHT * x_pos + DOWN * 0.5)
            lbl = MathTex(str(s), font_size=28, color=WHITE).move_to(sq)
            squares.add(VGroup(sq, lbl))
            x_pos += s * 0.5 + 0.3
        self.play(Write(header))
        self.play(LaggedStart(*[GrowFromCenter(sq) for sq in squares], lag_ratio=0.3))
        self.wait(d[4] - 3)
        self.play(FadeOut(header), FadeOut(squares))

        # --- Segment 5: F(4)=3, F(5)=5 ---
        header = Text("More Terms", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        f4 = MathTex(r"F(4) = F(2) + F(3) = 1 + 2 = 3", font_size=36, color=WHITE)
        f5 = MathTex(r"F(5) = F(3) + F(4) = 2 + 3 = 5", font_size=36, color=WHITE)
        f5.next_to(f4, DOWN, buff=0.5)
        self.play(Write(header))
        self.play(Write(f4))
        self.play(Write(f5))
        self.wait(d[5] - 3)
        self.play(FadeOut(header), FadeOut(f4), FadeOut(f5))

        # --- Segment 6: Full sequence ---
        header = Text("The Fibonacci Sequence", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        seq = MathTex(r"1,\; 1,\; 2,\; 3,\; 5,\; 8,\; 13,\; 21,\; \ldots", font_size=44, color=YELLOW)
        self.play(Write(header), Write(seq))
        self.wait(d[6] - 2)
        self.play(FadeOut(header), FadeOut(seq))

        # --- Segment 7: Spiral hint ---
        header = Text("The Famous Spiral", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        desc = Text("Fibonacci numbers create the\ngolden spiral found in nature", font_size=32, color=WHITE)
        spiral_hint = Text("Shells, flowers, galaxies...", font_size=28, color=YELLOW)
        spiral_hint.next_to(desc, DOWN, buff=0.5)
        self.play(Write(header))
        self.play(FadeIn(desc))
        self.play(FadeIn(spiral_hint))
        self.wait(d[7] - 3)
        self.play(FadeOut(header), FadeOut(desc), FadeOut(spiral_hint))

        # --- Segment 8: Recursive rule ---
        header = Text("The Recursive Rule", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        rule = MathTex(r"F(n) = F(n-1) + F(n-2)", font_size=46, color=YELLOW)
        desc = Text("Each term is the sum of the\ntwo terms before it", font_size=30, color=WHITE)
        desc.next_to(rule, DOWN, buff=0.5)
        self.play(Write(header), Write(rule))
        self.play(FadeIn(desc))
        self.wait(d[8] - 3)
        self.play(FadeOut(header), FadeOut(rule), FadeOut(desc))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("Recursion defines each term\nfrom previous terms", font_size=36, color=GOLD)
        sub = Text("Fibonacci: F(n) = F(n-1) + F(n-2)", font_size=28, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
