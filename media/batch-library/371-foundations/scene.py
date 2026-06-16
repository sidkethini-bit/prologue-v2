from manim import *

class ConditionalIfThenScene(Scene):
    D = [7.92, 9.48, 8.56, 9.07, 8.68, 9.67, 10.46, 11.42, 7.99, 10.17]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Conditional Statements", font_size=44, color=BLUE)
        subtitle = Text("If ... Then ...", font_size=30, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: P → Q format ---
        header = Text("The Logical Form", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        form = MathTex(r"P \rightarrow Q", font_size=52, color=YELLOW)
        desc = Text("If P is true, then Q must be true", font_size=30, color=WHITE)
        desc.next_to(form, DOWN, buff=0.5)
        self.play(Write(header), Write(form))
        self.play(FadeIn(desc))
        self.wait(d[1] - 3)
        self.play(FadeOut(header), FadeOut(form), FadeOut(desc))

        # --- Segment 2: Real example ---
        header = Text("Real-World Example", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        p_text = Text("If it rains", font_size=36, color=YELLOW)
        q_text = Text("the ground gets wet", font_size=36, color=GREEN)
        arrow = MathTex(r"\Rightarrow", font_size=48, color=WHITE)
        row = VGroup(p_text, arrow, q_text).arrange(RIGHT, buff=0.4)
        self.play(Write(header))
        self.play(FadeIn(p_text), GrowFromCenter(arrow), FadeIn(q_text))
        self.wait(d[2] - 2.5)
        self.play(FadeOut(header), FadeOut(row))

        # --- Segment 3: Input box → arrow → output box ---
        header = Text("Input Triggers Output", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        inbox = RoundedRectangle(width=2.5, height=1.2, color=YELLOW, fill_opacity=0.2, corner_radius=0.2).move_to(LEFT * 3)
        in_lbl = Text("Hypothesis P", font_size=26, color=YELLOW).move_to(inbox)
        outbox = RoundedRectangle(width=2.5, height=1.2, color=GREEN, fill_opacity=0.2, corner_radius=0.2).move_to(RIGHT * 3)
        out_lbl = Text("Conclusion Q", font_size=26, color=GREEN).move_to(outbox)
        arr = Arrow(inbox.get_right(), outbox.get_left(), color=WHITE, buff=0.2)
        self.play(Write(header))
        self.play(FadeIn(inbox), FadeIn(in_lbl))
        self.play(GrowArrow(arr))
        self.play(FadeIn(outbox), FadeIn(out_lbl))
        self.wait(d[3] - 3.5)
        self.play(FadeOut(header), FadeOut(inbox), FadeOut(in_lbl), FadeOut(outbox), FadeOut(out_lbl), FadeOut(arr))

        # --- Segment 4: True hypothesis → true conclusion ---
        header = Text("When P is TRUE", font_size=38, color=GREEN).to_edge(UP, buff=0.5)
        p_box = RoundedRectangle(width=2.5, height=1.0, color=GREEN, fill_opacity=0.3, corner_radius=0.2).move_to(LEFT * 2.5)
        p_lbl = Text("It rains", font_size=28, color=GREEN).move_to(p_box)
        q_box = RoundedRectangle(width=2.5, height=1.0, color=GREEN, fill_opacity=0.3, corner_radius=0.2).move_to(RIGHT * 2.5)
        q_lbl = Text("Ground is wet", font_size=28, color=GREEN).move_to(q_box)
        arr = Arrow(p_box.get_right(), q_box.get_left(), color=GREEN, buff=0.2)
        check = Text("Guaranteed!", font_size=32, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(Write(header), FadeIn(p_box), FadeIn(p_lbl))
        self.play(GrowArrow(arr), FadeIn(q_box), FadeIn(q_lbl))
        self.play(Write(check))
        self.wait(d[4] - 3)
        self.play(FadeOut(header), FadeOut(p_box), FadeOut(p_lbl), FadeOut(q_box), FadeOut(q_lbl), FadeOut(arr), FadeOut(check))

        # --- Segment 5: False hypothesis → no guarantee ---
        header = Text("When P is FALSE", font_size=38, color=RED).to_edge(UP, buff=0.5)
        p_box = RoundedRectangle(width=2.8, height=1.0, color=RED, fill_opacity=0.3, corner_radius=0.2).move_to(LEFT * 2.5)
        p_lbl = Text("It does NOT rain", font_size=26, color=RED).move_to(p_box)
        q_box = RoundedRectangle(width=2.5, height=1.0, color=GREY, fill_opacity=0.2, corner_radius=0.2).move_to(RIGHT * 2.5)
        q_lbl = Text("Ground wet?", font_size=26, color=GREY).move_to(q_box)
        question = Text("No guarantee either way!", font_size=32, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(Write(header), FadeIn(p_box), FadeIn(p_lbl))
        self.play(FadeIn(q_box), FadeIn(q_lbl))
        self.play(Write(question))
        self.wait(d[5] - 3)
        self.play(FadeOut(header), FadeOut(p_box), FadeOut(p_lbl), FadeOut(q_box), FadeOut(q_lbl), FadeOut(question))

        # --- Segment 6: Truth table header ---
        header = Text("Truth Table", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        cols = VGroup(
            Text("P", font_size=30, color=YELLOW),
            Text("Q", font_size=30, color=GREEN),
            MathTex(r"P \rightarrow Q", font_size=30, color=WHITE),
        ).arrange(RIGHT, buff=1.5).next_to(header, DOWN, buff=0.6)
        rows = VGroup()
        data = [("T", "T", "T", GREEN), ("T", "F", "F", RED), ("F", "T", "T", GREEN), ("F", "F", "T", GREEN)]
        for i, (p, q, r, c) in enumerate(data):
            row = VGroup(
                Text(p, font_size=28, color=YELLOW if p == "T" else RED),
                Text(q, font_size=28, color=GREEN if q == "T" else RED),
                Text(r, font_size=28, color=c),
            ).arrange(RIGHT, buff=1.5)
            row.next_to(cols, DOWN, buff=0.4 + i * 0.5)
            rows.add(row)
        self.play(Write(header), FadeIn(cols))
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3))
        self.wait(d[6] - 3)
        self.play(FadeOut(header), FadeOut(cols), FadeOut(rows))

        # --- Segment 7: Only T→F is false ---
        header = Text("The Key Insight", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        line1 = Text("A conditional is FALSE only when", font_size=32, color=WHITE)
        line2 = Text("the hypothesis is TRUE", font_size=32, color=YELLOW)
        line3 = Text("but the conclusion is FALSE", font_size=32, color=RED)
        VGroup(line1, line2, line3).arrange(DOWN, buff=0.4)
        self.play(Write(header))
        self.play(FadeIn(line1), FadeIn(line2), FadeIn(line3))
        self.wait(d[7] - 2.5)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2), FadeOut(line3))

        # --- Segment 8: Notation summary ---
        header = Text("Notation", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        items = VGroup(
            MathTex(r"P \rightarrow Q", font_size=40, color=YELLOW),
            Text("If P, then Q", font_size=32, color=WHITE),
            Text("P implies Q", font_size=32, color=WHITE),
            Text("P is sufficient for Q", font_size=32, color=WHITE),
        ).arrange(DOWN, buff=0.4)
        self.play(Write(header))
        self.play(LaggedStart(*[FadeIn(it) for it in items], lag_ratio=0.3))
        self.wait(d[8] - 2.5)
        self.play(FadeOut(header), FadeOut(items))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("A conditional guarantees the output\nonly when the input is true", font_size=36, color=GOLD)
        sub = Text("True hypothesis + False conclusion = ONLY case it fails", font_size=26, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
