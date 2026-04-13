from manim import *


class Rank136Scene(Scene):
    D = [6.91, 6.82, 5.79, 6.12, 6.19, 6.00, 5.93, 6.15, 5.57, 6.10]

    def construct(self):
        d = self.D
        u = 0.0
        title = Text("Rank by counting pivots", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        raw = IntegerMatrix([[1, 2, 3], [2, 4, 6], [1, 1, 0]], v_buff=0.3, h_buff=0.3).scale(0.9).shift(UP * 0.45)
        self.play(FadeIn(raw), run_time=0.6)
        u += 0.6
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        rref = IntegerMatrix([[1, 0, -3], [0, 1, 3], [0, 0, 0]], v_buff=0.3, h_buff=0.3).scale(0.9).shift(UP * 0.45)
        self.play(ReplacementTransform(raw, rref), run_time=0.75)
        u += 0.75
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        p1 = SurroundingRectangle(VGroup(rref.mob_matrix[0][0]), color=YELLOW, buff=0.12)
        p2 = SurroundingRectangle(VGroup(rref.mob_matrix[1][1]), color=YELLOW, buff=0.12)
        self.play(Create(p1), run_time=0.5)
        u += 0.5
        self.play(Create(p2), run_time=0.5)
        u += 0.5
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        rk = MathTex(r"\mathrm{rank}=2", font_size=40, color=GREEN).shift(DOWN * 1.85)
        self.play(Write(rk), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        zr = Text("All-zero rows have no pivot and signal dependence", font_size=24).shift(DOWN * 2.65)
        self.play(FadeIn(zr), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        self.play(FadeOut(zr), run_time=0.5)
        u += 0.5
        col = Text("Pivot columns in the original matrix spotlight column-space basis", font_size=22).shift(DOWN * 2.65)
        self.play(Write(col), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(col), run_time=0.5)
        u += 0.5
        bd = MathTex(r"\mathrm{rank}\le \min\{m,n\}", font_size=32).shift(DOWN * 2.65)
        self.play(FadeIn(bd), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(bd), run_time=0.5)
        u += 0.5
        vis = Text("Pivot highlights tie elimination steps to a simple tally", font_size=24).shift(DOWN * 2.65)
        self.play(Write(vis), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(vis), run_time=0.5)
        u += 0.5
        well = Text("Different echelon forms still agree on pivot count", font_size=26).shift(DOWN * 2.65)
        self.play(FadeIn(well), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(FadeOut(well), FadeOut(rk), FadeOut(p1), FadeOut(p2), FadeOut(rref), FadeOut(title), run_time=0.55)
        self.wait(0.5)
