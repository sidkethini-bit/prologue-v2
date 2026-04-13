from manim import *


class RowReduce130Scene(Scene):
    D = [6.75, 5.95, 7.11, 7.08, 6.51, 6.58, 6.75, 6.55, 6.99, 6.46]

    def construct(self):
        d = self.D
        u = 0.0
        title = Text("Row reduction to echelon form", font_size=36, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        op1 = Text("Swap rows", font_size=30, color=YELLOW).shift(UP * 1.85)
        m1 = MathTex(r"\begin{bmatrix}0&2&4\\1&1&3\end{bmatrix}", font_size=38).shift(DOWN * 0.2)
        m2 = MathTex(r"\begin{bmatrix}1&1&3\\0&2&4\end{bmatrix}", font_size=38).shift(DOWN * 0.2)
        self.play(FadeIn(op1), Write(m1), run_time=0.6)
        u += 0.6
        self.play(ReplacementTransform(m1, m2), run_time=0.65)
        u += 0.65
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        self.play(FadeOut(op1), run_time=0.5)
        u += 0.5
        op2 = Text("Scale a row", font_size=30, color=TEAL).shift(UP * 1.85)
        m3 = MathTex(r"\begin{bmatrix}1&1&3\\0&2&4\end{bmatrix}", font_size=38).shift(DOWN * 0.2)
        m4 = MathTex(r"\begin{bmatrix}1&1&3\\0&1&2\end{bmatrix}", font_size=38).shift(DOWN * 0.2)
        self.play(FadeIn(op2), run_time=0.5)
        u += 0.5
        self.play(ReplacementTransform(m2, m3), run_time=0.5)
        u += 0.5
        self.play(ReplacementTransform(m3, m4), run_time=0.65)
        u += 0.65
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        self.play(FadeOut(op2), run_time=0.5)
        u += 0.5
        op3 = Text("Add a multiple of one row to another", font_size=28, color=GREEN).shift(UP * 1.85)
        m5 = MathTex(r"\begin{bmatrix}1&1&3\\0&1&2\end{bmatrix}", font_size=38).shift(DOWN * 0.2)
        m6 = MathTex(r"\begin{bmatrix}1&0&1\\0&1&2\end{bmatrix}", font_size=38).shift(DOWN * 0.2)
        self.play(FadeIn(op3), run_time=0.55)
        u += 0.55
        self.play(ReplacementTransform(m4, m5), run_time=0.5)
        u += 0.5
        self.play(ReplacementTransform(m5, m6), run_time=0.7)
        u += 0.7
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        eq = Text("Each elementary row operation preserves the solution set", font_size=26).shift(DOWN * 2.45)
        self.play(FadeOut(op3), FadeIn(eq), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        self.play(FadeOut(eq), run_time=0.5)
        u += 0.5
        ec = Text("Echelon form: pivots step down and to the right", font_size=26).shift(DOWN * 2.45)
        self.play(Write(ec), Indicate(m6, color=YELLOW, scale_factor=1.05), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        self.play(FadeOut(ec), run_time=0.5)
        u += 0.5
        z = Text("Elimination clears entries below each pivot", font_size=26).shift(DOWN * 2.45)
        self.play(FadeIn(z), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(z), run_time=0.5)
        u += 0.5
        an = Text("Animate one operation at a time to read the matrix story", font_size=24).shift(DOWN * 2.45)
        self.play(Write(an), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(an), run_time=0.5)
        u += 0.5
        rk = Text("Echelon form exposes rank and consistency early", font_size=26).shift(DOWN * 2.45)
        self.play(FadeIn(rk), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(rk), run_time=0.5)
        u += 0.5
        fin = Text("These row moves power Gaussian elimination", font_size=28).shift(DOWN * 2.45)
        self.play(Write(fin), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(FadeOut(fin), FadeOut(m6), FadeOut(title), run_time=0.55)
        self.wait(0.5)
