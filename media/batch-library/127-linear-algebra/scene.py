from manim import *


class MatrixMult127Scene(Scene):
    D = [8.11, 5.95, 6.10, 6.72, 5.71, 6.55, 6.55, 5.91, 5.98, 6.91]

    def construct(self):
        d = self.D
        u = 0.0
        title = Text("Matrix multiply: row dot column", font_size=36, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        A = IntegerMatrix([[1, 2], [3, 4]], v_buff=0.32, h_buff=0.32).scale(0.82).shift(LEFT * 3.0 + DOWN * 0.15)
        B = IntegerMatrix([[5, 6], [7, 8]], v_buff=0.32, h_buff=0.32).scale(0.82).shift(LEFT * 0.15 + DOWN * 0.15)
        times = MathTex(r"\times", font_size=44).next_to(B, LEFT, buff=0.25)
        eq = MathTex("=", font_size=44).next_to(B, RIGHT, buff=0.35)
        C = IntegerMatrix([[19, 22], [43, 50]], v_buff=0.32, h_buff=0.32).scale(0.82).next_to(eq, RIGHT, buff=0.35)
        self.play(FadeIn(A), FadeIn(B), Write(times), run_time=0.6)
        u += 0.6
        self.play(Write(eq), FadeIn(C), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        dotnote = MathTex(r"\text{dot product}", font_size=28, color=YELLOW).next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(dotnote), run_time=0.5)
        u += 0.5
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        r0 = SurroundingRectangle(A.get_rows()[0], color=YELLOW, buff=0.14)
        c0 = SurroundingRectangle(B.get_columns()[0], color=TEAL, buff=0.14)
        c00 = SurroundingRectangle(VGroup(C.mob_matrix[0][0]), color=GREEN, buff=0.16)
        self.play(Create(r0), Create(c0), run_time=0.55)
        u += 0.55
        self.play(Create(c00), Indicate(C.mob_matrix[0][0], color=GREEN), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        step = MathTex(r"1\cdot5+2\cdot7=19", font_size=30).shift(DOWN * 2.35)
        self.play(Write(step), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        self.play(FadeOut(r0), FadeOut(c0), FadeOut(c00), FadeOut(step), run_time=0.5)
        u += 0.5
        r1 = SurroundingRectangle(A.get_rows()[1], color=YELLOW, buff=0.14)
        c1 = SurroundingRectangle(B.get_columns()[0], color=TEAL, buff=0.14)
        c10 = SurroundingRectangle(VGroup(C.mob_matrix[1][0]), color=GREEN, buff=0.16)
        self.play(Create(r1), Create(c1), run_time=0.55)
        u += 0.55
        self.play(Create(c10), Indicate(C.mob_matrix[1][0], color=GREEN), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        mid = Text("Inner size must match for every dot product", font_size=26).shift(DOWN * 2.35)
        self.play(FadeIn(mid), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(mid), FadeOut(r1), FadeOut(c1), FadeOut(c10), run_time=0.5)
        u += 0.5
        lbl = Text("Rows of A index the output row", font_size=26, color=YELLOW).shift(DOWN * 2.35)
        self.play(FadeIn(lbl), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(lbl), run_time=0.5)
        u += 0.5
        lbl2 = Text("Columns of B index the output column", font_size=26, color=TEAL).shift(DOWN * 2.35)
        self.play(FadeIn(lbl2), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(lbl2), FadeOut(dotnote), run_time=0.5)
        u += 0.5
        fin = Text("Every entry repeats the same row-column dot recipe", font_size=26).shift(DOWN * 2.35)
        self.play(Write(fin), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(
            FadeOut(fin),
            FadeOut(A),
            FadeOut(B),
            FadeOut(C),
            FadeOut(times),
            FadeOut(eq),
            FadeOut(title),
            run_time=0.55,
        )
        self.wait(0.5)
