from manim import *

class TruthTableScene(Scene):
    D = [8.04, 6.91, 8.66, 7.32, 6.60, 7.06, 4.20, 6.65, 8.54]

    def construct(self):
        d = self.D

        # seg_00: "Logical statements … truth tables step by step."
        title = Text("Truth Tables", font_size=48, color=BLUE)
        sub = Text("Building logic step by step", font_size=28, color=GREY_B).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=2.5)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=2.0)
        self.wait(d[0] - 4.5)

        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # seg_01: "A proposition is true or false."
        prop_text = Text("Proposition: a statement that is", font_size=28, color=WHITE).shift(UP * 0.5)
        t_box = VGroup(
            Rectangle(width=1.5, height=0.8, color=GREEN, fill_opacity=0.3),
            Text("TRUE", font_size=24, color=GREEN),
        ).arrange(ORIGIN).shift(DOWN * 0.5 + LEFT * 1.5)
        f_box = VGroup(
            Rectangle(width=1.5, height=0.8, color=RED, fill_opacity=0.3),
            Text("FALSE", font_size=24, color=RED),
        ).arrange(ORIGIN).shift(DOWN * 0.5 + RIGHT * 1.5)
        or_text = Text("or", font_size=24, color=GREY_B).move_to(DOWN * 0.5)
        self.play(Write(prop_text), run_time=2.0)
        self.play(FadeIn(t_box), FadeIn(or_text), FadeIn(f_box), run_time=2.0)
        self.wait(d[1] - 4.0)

        # seg_02: "Variables P and Q …"
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        p_var = MathTex("P", font_size=48, color=BLUE).shift(LEFT * 2 + UP * 0.5)
        q_var = MathTex("Q", font_size=48, color=RED).shift(RIGHT * 2 + UP * 0.5)
        p_vals = VGroup(
            Text("T or F", font_size=24, color=GREY_B),
        ).next_to(p_var, DOWN, buff=0.3)
        q_vals = VGroup(
            Text("T or F", font_size=24, color=GREY_B),
        ).next_to(q_var, DOWN, buff=0.3)
        self.play(Write(p_var), Write(q_var), run_time=2.0)
        self.play(FadeIn(p_vals), FadeIn(q_vals), run_time=2.0)
        self.wait(d[2] - 4.0)

        # transition
        self.wait(0.6)

        # seg_03: "AND means both must be true."
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        and_label = MathTex(r"P \wedge Q", font_size=44, color=YELLOW).to_edge(UP, buff=0.5)
        and_desc = Text("AND: both must be true", font_size=28, color=YELLOW).next_to(and_label, DOWN, buff=0.2)
        and_example = VGroup(
            MathTex(r"T \wedge T = T", font_size=30, color=GREEN),
            MathTex(r"T \wedge F = F", font_size=30, color=RED),
        ).arrange(DOWN, buff=0.3).shift(DOWN * 0.5)
        self.play(Write(and_label), FadeIn(and_desc), run_time=2.5)
        self.play(Write(and_example), run_time=3.0)
        self.wait(d[3] - 5.5)

        # seg_04: "OR means at least one is true."
        self.play(FadeOut(and_label), FadeOut(and_desc), FadeOut(and_example), run_time=0.5)
        or_label = MathTex(r"P \vee Q", font_size=44, color=GREEN).to_edge(UP, buff=0.5)
        or_desc = Text("OR: at least one true", font_size=28, color=GREEN).next_to(or_label, DOWN, buff=0.2)
        or_example = VGroup(
            MathTex(r"F \vee F = F", font_size=30, color=RED),
            MathTex(r"T \vee F = T", font_size=30, color=GREEN),
        ).arrange(DOWN, buff=0.3).shift(DOWN * 0.5)
        self.play(Write(or_label), FadeIn(or_desc), run_time=2.0)
        self.play(Write(or_example), run_time=2.5)
        self.wait(d[4] - 5.0)

        # seg_05: "NOT flips the value."
        self.play(FadeOut(or_label), FadeOut(or_desc), FadeOut(or_example), run_time=0.5)
        not_label = MathTex(r"\neg P", font_size=44, color=ORANGE).to_edge(UP, buff=0.5)
        not_desc = Text("NOT: flips the value", font_size=28, color=ORANGE).next_to(not_label, DOWN, buff=0.2)
        not_example = VGroup(
            MathTex(r"\neg T = F", font_size=30, color=RED),
            MathTex(r"\neg F = T", font_size=30, color=GREEN),
        ).arrange(DOWN, buff=0.3).shift(DOWN * 0.5)
        self.play(Write(not_label), FadeIn(not_desc), run_time=2.0)
        self.play(Write(not_example), run_time=2.5)
        self.wait(d[5] - 5.0)

        # transition
        self.wait(0.8)

        # seg_06: "Now let's build a complete truth table for P AND Q."
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        tt_title = MathTex(r"P \wedge Q \text{ Truth Table}", font_size=36, color=YELLOW).to_edge(UP, buff=0.4)
        self.play(Write(tt_title), run_time=2.0)
        self.wait(d[6] - 2.0)

        # transition
        self.wait(0.5)

        # seg_07: "Row by row …"
        headers = VGroup(
            MathTex("P", font_size=30, color=BLUE),
            MathTex("Q", font_size=30, color=RED),
            MathTex(r"P \wedge Q", font_size=30, color=YELLOW),
        ).arrange(RIGHT, buff=1.2).shift(UP * 1.2)
        hline = Line(LEFT * 3.5, RIGHT * 3.5, color=GREY, stroke_width=1).next_to(headers, DOWN, buff=0.15)
        self.play(FadeIn(headers), Create(hline), run_time=1.0)

        rows_data = [("T", "T", "T", GREEN), ("T", "F", "F", RED), ("F", "T", "F", RED), ("F", "F", "F", RED)]
        row_time = (d[7] - 1.0) / 4
        for j, (p, q, result, color) in enumerate(rows_data):
            row = VGroup(
                MathTex(p, font_size=28),
                MathTex(q, font_size=28),
                MathTex(result, font_size=28, color=color),
            ).arrange(RIGHT, buff=1.2).shift(UP * (0.5 - j * 0.6))
            self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=row_time * 0.6)
            self.wait(row_time * 0.4)

        # seg_08: "Truth tables let us verify …"
        takeaway = Text(
            "Truth tables: systematic verification of logic",
            font_size=26, color=GREY_A,
        ).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.5)
        self.wait(d[8] - 2.5)

        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
        self.wait(0.3)
