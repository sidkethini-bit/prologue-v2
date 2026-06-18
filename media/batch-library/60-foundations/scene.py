from manim import *

class PermutationsCombinationsScene(Scene):
    D = [8.32, 8.83, 8.76, 6.69, 11.04, 8.66, 10.58, 8.32, 8.2, 10.27]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Permutations & Combinations", font_size=42, color=BLUE)
        subtitle = Text("Does Order Matter?", font_size=30, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Three colored balls ---
        header = Text("Three Colored Balls", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        balls = VGroup(
            Circle(radius=0.4, color=RED, fill_opacity=0.8, fill_color=RED).move_to(LEFT * 2),
            Circle(radius=0.4, color=GREEN, fill_opacity=0.8, fill_color=GREEN),
            Circle(radius=0.4, color=BLUE_D, fill_opacity=0.8, fill_color=BLUE_D).move_to(RIGHT * 2),
        )
        labels = VGroup(
            Text("R", font_size=28, color=WHITE).move_to(balls[0]),
            Text("G", font_size=28, color=WHITE).move_to(balls[1]),
            Text("B", font_size=28, color=WHITE).move_to(balls[2]),
        )
        self.play(Write(header))
        self.play(LaggedStart(*[GrowFromCenter(b) for b in balls], lag_ratio=0.2))
        self.play(FadeIn(labels))
        self.wait(d[1] - 2.5)
        self.play(FadeOut(header), FadeOut(balls), FadeOut(labels))

        # --- Segment 2: Permutation: order matters ---
        header = Text("Permutation: Order MATTERS", font_size=38, color=YELLOW).to_edge(UP, buff=0.5)
        desc = Text("How many ways to arrange all 3?", font_size=30, color=WHITE)
        desc.next_to(header, DOWN, buff=0.5)
        self.play(Write(header), FadeIn(desc))
        self.wait(d[2] - 2)

        # --- Segment 3: Show arrangements ---
        arrangements = VGroup(
            Text("R G B", font_size=28, color=WHITE),
            Text("R B G", font_size=28, color=WHITE),
            Text("G R B", font_size=28, color=WHITE),
            Text("G B R", font_size=28, color=WHITE),
            Text("B R G", font_size=28, color=WHITE),
            Text("B G R", font_size=28, color=WHITE),
        ).arrange_in_grid(rows=3, cols=2, buff=0.4)
        self.play(LaggedStart(*[FadeIn(a) for a in arrangements], lag_ratio=0.15))
        self.wait(d[3] - 1.5)

        # --- Segment 4: 3! = 6 ---
        result = MathTex(r"3! = 3 \times 2 \times 1 = 6", font_size=40, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(Write(result))
        self.wait(d[4] - 1.5)
        self.play(FadeOut(header), FadeOut(desc), FadeOut(arrangements), FadeOut(result))

        # --- Segment 5: Combination: order doesn't matter ---
        header = Text("Combination: Order Does NOT Matter", font_size=36, color=GREEN).to_edge(UP, buff=0.5)
        desc = Text("How many ways to choose 2 from 3?", font_size=30, color=WHITE)
        desc.next_to(header, DOWN, buff=0.5)
        self.play(Write(header), FadeIn(desc))
        self.wait(d[5] - 2)

        # --- Segment 6: Choose 2 from 3 ---
        choices = VGroup(
            Text("{R, G}", font_size=32, color=WHITE),
            Text("{R, B}", font_size=32, color=WHITE),
            Text("{G, B}", font_size=32, color=WHITE),
        ).arrange(DOWN, buff=0.4)
        result = MathTex(r"\binom{3}{2} = 3", font_size=40, color=GREEN).next_to(choices, DOWN, buff=0.5)
        self.play(LaggedStart(*[FadeIn(c) for c in choices], lag_ratio=0.3))
        self.play(Write(result))
        self.wait(d[6] - 2.5)
        self.play(FadeOut(header), FadeOut(desc), FadeOut(choices), FadeOut(result))

        # --- Segment 7: Formulas side by side ---
        header = Text("The Formulas", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        perm = VGroup(
            Text("Permutation", font_size=30, color=YELLOW),
            MathTex(r"P(n, r) = \frac{n!}{(n-r)!}", font_size=36, color=YELLOW),
        ).arrange(DOWN, buff=0.3).move_to(LEFT * 3)
        comb = VGroup(
            Text("Combination", font_size=30, color=GREEN),
            MathTex(r"C(n, r) = \frac{n!}{r!(n-r)!}", font_size=36, color=GREEN),
        ).arrange(DOWN, buff=0.3).move_to(RIGHT * 3)
        self.play(Write(header))
        self.play(FadeIn(perm), FadeIn(comb))
        self.wait(d[7] - 2.5)
        self.play(FadeOut(header), FadeOut(perm), FadeOut(comb))

        # --- Segment 8: Key difference ---
        header = Text("The Key Difference", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        line1 = Text("Permutation: arrangement matters", font_size=30, color=YELLOW)
        ex1 = Text("AB is different from BA", font_size=26, color=GREY)
        line2 = Text("Combination: only selection matters", font_size=30, color=GREEN)
        ex2 = Text("{A,B} is the same as {B,A}", font_size=26, color=GREY)
        VGroup(line1, ex1, line2, ex2).arrange(DOWN, buff=0.35)
        self.play(Write(header))
        self.play(FadeIn(line1), FadeIn(ex1))
        self.play(FadeIn(line2), FadeIn(ex2))
        self.wait(d[8] - 3)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(ex1), FadeOut(line2), FadeOut(ex2))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("Permutations count ordered arrangements\nCombinations count unordered selections", font_size=34, color=GOLD)
        sub = Text("Ask: does order matter?", font_size=30, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
