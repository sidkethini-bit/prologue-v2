from manim import *


class LU142Scene(Scene):
    D = [7.51, 6.72, 7.08, 7.13, 6.60, 7.20, 5.81, 6.67, 6.65, 6.99]

    def construct(self):
        d = self.D
        u = 0.0
        title = Text("LU decomposition: lower times upper", font_size=34, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        fac = MathTex(r"A=LU", font_size=44).shift(UP * 1.05)
        self.play(Write(fac), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        Lm = IntegerMatrix([[1, 0, 0], [2, 1, 0], [-1, 3, 1]], v_buff=0.28, h_buff=0.28).scale(0.75).shift(LEFT * 2.4 + DOWN * 0.35)
        Um = IntegerMatrix([[2, 1, -1], [0, 1, 2], [0, 0, 4]], v_buff=0.28, h_buff=0.28).scale(0.75).shift(RIGHT * 2.4 + DOWN * 0.35)
        times = MathTex(r"\times", font_size=40).move_to(DOWN * 0.35)
        self.play(FadeIn(Lm), Write(times), run_time=0.55)
        u += 0.55
        self.play(FadeIn(Um), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        low = Text("L: ones on diagonal, multipliers below", font_size=24, color=BLUE).shift(DOWN * 2.25)
        self.play(Write(low), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        self.play(FadeOut(low), run_time=0.5)
        u += 0.5
        up = Text("U: upper triangular echelon shape", font_size=26, color=TEAL).shift(DOWN * 2.25)
        self.play(FadeIn(up), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        self.play(FadeOut(up), run_time=0.5)
        u += 0.5
        Am = IntegerMatrix([[2, 1, -1], [4, 3, 0], [-2, 2, 11]], v_buff=0.28, h_buff=0.28).scale(0.75).shift(DOWN * 0.35)
        self.play(FadeOut(Lm), FadeOut(Um), FadeOut(times), run_time=0.5)
        u += 0.5
        self.play(FadeIn(Am), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        sol = MathTex(r"A\mathbf{x}=\mathbf{b}\Rightarrow L\mathbf{y}=\mathbf{b},\ U\mathbf{x}=\mathbf{y}", font_size=24).shift(DOWN * 2.25)
        self.play(Write(sol), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(sol), run_time=0.5)
        u += 0.5
        rhs = Text("Reuse L and U for many right-hand sides", font_size=26).shift(DOWN * 2.25)
        self.play(FadeIn(rhs), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(rhs), run_time=0.5)
        u += 0.5
        fw = Text("Forward solve on L introduces unknowns in order", font_size=24).shift(DOWN * 2.25)
        self.play(Write(fw), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(fw), run_time=0.5)
        u += 0.5
        bk = Text("Back substitution on U matches elimination finish", font_size=24).shift(DOWN * 2.25)
        self.play(FadeIn(bk), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(FadeOut(bk), FadeOut(Am), FadeOut(fac), FadeOut(title), run_time=0.55)
        self.wait(0.5)
