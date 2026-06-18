from manim import *

class BiconditionalScene(Scene):
    D = [9.02, 9.91, 9.07, 9.38, 7.29, 9.43, 8.54, 8.47, 8.66, 9.16]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Biconditional Statements", font_size=42, color=BLUE)
        subtitle = Text("If and Only If", font_size=30, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: If-then recap ---
        header = Text("Recall: Conditional", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        cond = MathTex(r"P \rightarrow Q", font_size=48, color=YELLOW)
        desc = Text("If P, then Q (one direction)", font_size=30, color=WHITE)
        desc.next_to(cond, DOWN, buff=0.5)
        self.play(Write(header), Write(cond))
        self.play(FadeIn(desc))
        self.wait(d[1] - 2.5)
        self.play(FadeOut(header), FadeOut(cond), FadeOut(desc))

        # --- Segment 2: Biconditional P ↔ Q ---
        header = Text("Biconditional", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        bicond = MathTex(r"P \leftrightarrow Q", font_size=52, color=YELLOW)
        desc = Text("P if and only if Q", font_size=32, color=WHITE)
        desc.next_to(bicond, DOWN, buff=0.5)
        self.play(Write(header), Write(bicond))
        self.play(FadeIn(desc))
        self.wait(d[2] - 2.5)
        self.play(FadeOut(header), FadeOut(bicond), FadeOut(desc))

        # --- Segment 3: Means P→Q AND Q→P ---
        header = Text("What It Means", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        eq = MathTex(r"P \leftrightarrow Q \;\equiv\; (P \rightarrow Q) \;\wedge\; (Q \rightarrow P)", font_size=34, color=YELLOW)
        desc = Text("BOTH directions must hold", font_size=30, color=WHITE)
        desc.next_to(eq, DOWN, buff=0.5)
        self.play(Write(header), Write(eq))
        self.play(FadeIn(desc))
        self.wait(d[3] - 2.5)
        self.play(FadeOut(header), FadeOut(eq), FadeOut(desc))

        # --- Segment 4: Example ---
        header = Text("Example", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        p_text = Text("A triangle is equilateral", font_size=30, color=YELLOW)
        iff = MathTex(r"\Longleftrightarrow", font_size=44, color=WHITE)
        q_text = Text("All angles are 60 degrees", font_size=30, color=GREEN)
        row = VGroup(p_text, iff, q_text).arrange(RIGHT, buff=0.3)
        self.play(Write(header))
        self.play(FadeIn(row))
        self.wait(d[4] - 2)
        self.play(FadeOut(header), FadeOut(row))

        # --- Segment 5: Forward direction ---
        header = Text("Forward Direction", font_size=38, color=GREEN).to_edge(UP, buff=0.5)
        fwd = Text("If equilateral, then all angles 60", font_size=32, color=GREEN)
        check = Text("TRUE", font_size=36, color=GREEN).next_to(fwd, DOWN, buff=0.5)
        self.play(Write(header), FadeIn(fwd))
        self.play(Write(check))
        self.wait(d[5] - 2.5)
        self.play(FadeOut(header), FadeOut(fwd), FadeOut(check))

        # --- Segment 6: Backward direction ---
        header = Text("Backward Direction", font_size=38, color=GREEN).to_edge(UP, buff=0.5)
        bwd = Text("If all angles 60, then equilateral", font_size=32, color=GREEN)
        check2 = Text("ALSO TRUE", font_size=36, color=GREEN).next_to(bwd, DOWN, buff=0.5)
        self.play(Write(header), FadeIn(bwd))
        self.play(Write(check2))
        self.wait(d[6] - 2.5)
        self.play(FadeOut(header), FadeOut(bwd), FadeOut(check2))

        # --- Segment 7: Both must hold ---
        header = Text("Both Directions Required", font_size=38, color=YELLOW).to_edge(UP, buff=0.5)
        line1 = MathTex(r"P \rightarrow Q \quad \checkmark", font_size=38, color=GREEN)
        line2 = MathTex(r"Q \rightarrow P \quad \checkmark", font_size=38, color=GREEN)
        line2.next_to(line1, DOWN, buff=0.4)
        result = MathTex(r"\therefore\; P \leftrightarrow Q", font_size=42, color=YELLOW)
        result.next_to(line2, DOWN, buff=0.5)
        self.play(Write(header))
        self.play(Write(line1))
        self.play(Write(line2))
        self.play(Write(result))
        self.wait(d[7] - 3.5)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2), FadeOut(result))

        # --- Segment 8: Truth table ---
        header = Text("Truth Table", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        cols = VGroup(
            Text("P", font_size=28, color=YELLOW),
            Text("Q", font_size=28, color=GREEN),
            MathTex(r"P \leftrightarrow Q", font_size=28, color=WHITE),
        ).arrange(RIGHT, buff=1.5).next_to(header, DOWN, buff=0.5)
        data = [("T", "T", "T", GREEN), ("T", "F", "F", RED), ("F", "T", "F", RED), ("F", "F", "T", GREEN)]
        rows = VGroup()
        for i, (p, q, r, c) in enumerate(data):
            row = VGroup(
                Text(p, font_size=26, color=YELLOW if p == "T" else RED),
                Text(q, font_size=26, color=GREEN if q == "T" else RED),
                Text(r, font_size=26, color=c),
            ).arrange(RIGHT, buff=1.5)
            row.next_to(cols, DOWN, buff=0.35 + i * 0.45)
            rows.add(row)
        desc = Text("True when P and Q have the SAME truth value", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.3)
        self.play(Write(header), FadeIn(cols))
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.2))
        self.play(FadeIn(desc))
        self.wait(d[8] - 3)
        self.play(FadeOut(header), FadeOut(cols), FadeOut(rows), FadeOut(desc))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("A biconditional is true when both\nconditions agree (both true or both false)", font_size=34, color=GOLD)
        sub = MathTex(r"P \leftrightarrow Q \equiv (P \rightarrow Q) \wedge (Q \rightarrow P)", font_size=28, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
