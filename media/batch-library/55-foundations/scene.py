from manim import *

class SigmaNotationScene(Scene):
    D = [7.2, 8.32, 9.52, 9.69, 6.4, 5.73, 9.81, 10.41, 9.24, 9.88]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Sigma Notation", font_size=44, color=BLUE)
        subtitle = Text("Compact Summation", font_size=30, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Big sigma ---
        header = Text("The Sigma Symbol", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        sigma = MathTex(r"\sum", font_size=96, color=YELLOW)
        desc = Text("Greek capital letter Sigma\nmeans 'add them up'", font_size=30, color=WHITE)
        desc.next_to(sigma, DOWN, buff=0.5)
        self.play(Write(header), Write(sigma))
        self.play(FadeIn(desc))
        self.wait(d[1] - 2.5)
        self.play(FadeOut(header), FadeOut(sigma), FadeOut(desc))

        # --- Segment 2: Anatomy ---
        header = Text("Anatomy of Sigma Notation", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        full = MathTex(r"\sum_{i=1}^{n} f(i)", font_size=56, color=WHITE)
        lbl_bot = Text("Start value", font_size=24, color=GREEN).next_to(full, DOWN, buff=0.3).shift(LEFT * 1.2)
        lbl_top = Text("End value", font_size=24, color=RED).next_to(full, UP, buff=0.1).shift(RIGHT * 0.5)
        lbl_body = Text("Formula", font_size=24, color=YELLOW).next_to(full, RIGHT, buff=0.5)
        self.play(Write(header), Write(full))
        self.play(FadeIn(lbl_bot), FadeIn(lbl_top), FadeIn(lbl_body))
        self.wait(d[2] - 3)
        self.play(FadeOut(header), FadeOut(full), FadeOut(lbl_bot), FadeOut(lbl_top), FadeOut(lbl_body))

        # --- Segment 3: Example ---
        header = Text("Example", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        ex = MathTex(r"\sum_{i=1}^{4} i^2", font_size=52, color=YELLOW)
        desc = Text("Sum of i squared, from i=1 to 4", font_size=28, color=WHITE)
        desc.next_to(ex, DOWN, buff=0.5)
        self.play(Write(header), Write(ex))
        self.play(FadeIn(desc))
        self.wait(d[3] - 2.5)
        self.play(FadeOut(header), FadeOut(ex), FadeOut(desc))

        # --- Segment 4: Expand ---
        header = Text("Expanding the Sum", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        expanded = MathTex(r"1^2 + 2^2 + 3^2 + 4^2", font_size=44, color=WHITE)
        self.play(Write(header), Write(expanded))
        self.wait(d[4] - 2)

        # --- Segment 5: Compute each ---
        computed = MathTex(r"= 1 + 4 + 9 + 16", font_size=44, color=YELLOW)
        computed.next_to(expanded, DOWN, buff=0.5)
        self.play(Write(computed))
        self.wait(d[5] - 1.5)

        # --- Segment 6: Total ---
        total = MathTex(r"= 30", font_size=52, color=GREEN)
        total.next_to(computed, DOWN, buff=0.5)
        self.play(Write(total))
        self.wait(d[6] - 1.5)
        self.play(FadeOut(header), FadeOut(expanded), FadeOut(computed), FadeOut(total))

        # --- Segment 7: Second example ---
        header = Text("Another Example", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        ex2 = MathTex(r"\sum_{k=0}^{3} (2k+1)", font_size=46, color=YELLOW)
        exp2 = MathTex(r"= 1 + 3 + 5 + 7 = 16", font_size=40, color=GREEN)
        exp2.next_to(ex2, DOWN, buff=0.5)
        self.play(Write(header), Write(ex2))
        self.play(Write(exp2))
        self.wait(d[7] - 2.5)
        self.play(FadeOut(header), FadeOut(ex2), FadeOut(exp2))

        # --- Segment 8: Why sigma ---
        header = Text("Why Use Sigma?", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        line1 = Text("Compact way to write long sums", font_size=32, color=WHITE)
        line2 = Text("Works for any number of terms", font_size=32, color=YELLOW)
        line2.next_to(line1, DOWN, buff=0.5)
        ex = MathTex(r"\sum_{i=1}^{100} i \quad \text{instead of } 1+2+3+\cdots+100", font_size=30, color=GREEN)
        ex.next_to(line2, DOWN, buff=0.5)
        self.play(Write(header))
        self.play(FadeIn(line1), FadeIn(line2))
        self.play(FadeIn(ex))
        self.wait(d[8] - 3)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2), FadeOut(ex))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("Sigma notation compactly represents\nthe sum of a sequence of terms", font_size=36, color=GOLD)
        sub = MathTex(r"\sum_{i=a}^{b} f(i) = f(a) + f(a{+}1) + \cdots + f(b)", font_size=30, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
