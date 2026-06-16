from manim import *


class PEMDASScene(Scene):
    D = [8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 8.0]

    def construct(self):
        d = self.D

        # Seg 0: Title
        title = Text("Order of Operations", font_size=42, color=BLUE)
        sub = Text("PEMDAS", font_size=28, color=YELLOW).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=0.8)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(d[0] - 1.3)

        # Seg 1: PEMDAS breakdown
        self.play(FadeOut(title), FadeOut(sub), run_time=0.5)
        letters = VGroup(
            Text("P", font_size=48, color=RED),
            Text("E", font_size=48, color=ORANGE),
            Text("M", font_size=48, color=YELLOW),
            Text("D", font_size=48, color=YELLOW),
            Text("A", font_size=48, color=GREEN),
            Text("S", font_size=48, color=GREEN),
        ).arrange(RIGHT, buff=0.4).move_to(UP * 1.2)
        meanings = VGroup(
            Text("Parentheses", font_size=22),
            Text("Exponents", font_size=22),
            Text("Multiply", font_size=22),
            Text("Divide", font_size=22),
            Text("Add", font_size=22),
            Text("Subtract", font_size=22),
        )
        for i, m in enumerate(meanings):
            m.next_to(letters[i], DOWN, buff=0.3)
        self.play(FadeIn(letters), run_time=0.6)
        self.play(FadeIn(meanings), run_time=0.6)
        self.wait(d[1] - 1.7)

        # Seg 2: Show expression
        self.play(FadeOut(letters), FadeOut(meanings), run_time=0.4)
        header = Text("Example 1", font_size=28, color=GRAY).to_edge(UP, buff=0.4)
        expr = MathTex(r"2", r"+", r"3", r"\times", r"4", font_size=60)
        expr.arrange(RIGHT, buff=0.2)
        self.play(FadeIn(header), Write(expr), run_time=0.8)
        q = Text("Which operation first?", font_size=28, color=GRAY).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(q), run_time=0.4)
        self.wait(d[2] - 1.6)

        # Seg 3: Highlight multiply first
        self.play(FadeOut(q), run_time=0.3)
        prod = VGroup(expr[2], expr[3], expr[4])
        box = SurroundingRectangle(prod, color=GREEN, buff=0.12)
        rule = Text("Multiply before add", font_size=30, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(Create(box), FadeIn(rule), run_time=0.6)
        self.wait(d[3] - 0.9)

        # Seg 4: Compute 3×4=12
        self.play(FadeOut(rule), run_time=0.3)
        step1 = MathTex(r"3 \times 4 = 12", font_size=36, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(Write(step1), run_time=0.5)
        self.wait(d[4] - 0.8)

        # Seg 5: Simplify to 2+12=14
        self.play(FadeOut(box), FadeOut(step1), run_time=0.3)
        expr2 = MathTex(r"2 + 12 = 14", font_size=60).move_to(expr)
        self.play(ReplacementTransform(expr, expr2), run_time=0.8)
        box2 = SurroundingRectangle(expr2, color=BLUE, buff=0.15)
        self.play(Create(box2), run_time=0.5)
        self.wait(d[5] - 1.6)

        # Seg 6: Parentheses example
        self.play(FadeOut(expr2), FadeOut(box2), FadeOut(header), run_time=0.4)
        header2 = Text("Example 2: Parentheses change order", font_size=28, color=GRAY).to_edge(UP, buff=0.4)
        paren = MathTex(r"(2 + 3)", r"\times", r"4", font_size=60)
        paren.arrange(RIGHT, buff=0.2)
        self.play(FadeIn(header2), Write(paren), run_time=0.8)
        pbox = SurroundingRectangle(paren[0], color=RED, buff=0.1)
        self.play(Create(pbox), run_time=0.4)
        self.wait(d[6] - 1.6)

        # Seg 7: Solve parentheses
        note = Text("Parentheses first: 2+3=5", font_size=28, color=RED).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.4)
        self.wait(d[7] - 0.4)

        # Seg 8: Result
        self.play(FadeOut(pbox), FadeOut(note), run_time=0.3)
        result = MathTex(r"5 \times 4 = 20", font_size=60).move_to(paren)
        self.play(ReplacementTransform(paren, result), run_time=0.8)
        compare = Text("14 vs 20 — order matters!", font_size=28, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(compare), run_time=0.4)
        self.wait(d[8] - 1.5)

        # Seg 9: Takeaway
        self.play(FadeOut(result), FadeOut(compare), FadeOut(header2), run_time=0.4)
        key = Text("Key Takeaway", font_size=36, color=GOLD).move_to(UP * 0.8)
        tip = Text("Follow PEMDAS: the order of operations matters!", font_size=30).move_to(DOWN * 0.2)
        self.play(Write(key), run_time=0.5)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(d[9] - 1.4 - 0.5)
        self.play(FadeOut(key), FadeOut(tip), run_time=0.5)
