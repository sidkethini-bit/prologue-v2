from manim import *


class CramerRuleScene(Scene):
    D = [6.22, 7.95, 5.35, 8.65, 8.65, 6.22, 8.12, 6.18, 6.02, 7.08]

    def construct(self):
        d = self.D
        fs = 30

        h = Text("Cramer's rule (2×2)", font_size=fs + 8)
        self.play(Write(h), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(FadeOut(h), run_time=0.55)
        m = MathTex(
            r"\begin{bmatrix} a & b \\ c & d \end{bmatrix}",
            font_size=fs + 20,
        )
        det = MathTex(r"D = ad - bc", font_size=fs + 10).next_to(m, DOWN, buff=0.4)
        self.play(Write(m), run_time=0.75)
        self.play(Write(det), run_time=0.65)
        self.wait(d[1] - 0.75 - 0.65 - 0.55)

        self.play(FadeOut(det), run_time=0.55)
        nz = Text("If D ≠ 0 → unique solution", font_size=28, color=GREEN).next_to(m, DOWN, buff=0.35)
        self.play(FadeIn(nz), run_time=0.55)
        self.wait(d[2] - 0.55 - 0.55)

        self.play(FadeOut(nz), m.animate.to_edge(LEFT).scale(0.55), run_time=0.65)
        dx = MathTex(
            r"x = \frac{D_x}{D}",
            font_size=fs + 14,
        ).shift(RIGHT * 1.8 + UP * 0.6)
        dxt = Text("constants replace x-column", font_size=20, color=GRAY_A).next_to(dx, DOWN)
        self.play(Write(dx), run_time=0.75)
        self.play(FadeIn(dxt), run_time=0.55)
        self.wait(d[3] - 0.75 - 0.55 - 0.65)

        self.play(FadeOut(dxt), run_time=0.55)
        dy = MathTex(r"y = \frac{D_y}{D}", font_size=fs + 14).next_to(dx, DOWN, buff=0.45)
        dyt = Text("constants replace y-column", font_size=20, color=GRAY_A).next_to(dy, DOWN)
        self.play(Write(dy), run_time=0.75)
        self.play(FadeIn(dyt), run_time=0.55)
        self.wait(d[4] - 0.75 - 0.55 - 0.55)

        self.play(FadeOut(dx), FadeOut(dy), FadeOut(dyt), FadeOut(m), run_time=0.55)
        sys_tex = MathTex(r"x + y = 5", r"\quad", r"x - y = 1", font_size=fs + 12)
        self.play(Write(sys_tex), run_time=0.75)
        self.wait(d[5] - 0.75 - 0.55)

        self.play(sys_tex.animate.to_edge(UP), run_time=0.65)
        cal = VGroup(
            MathTex(r"D = (1)(-1) - (1)(1) = -2", font_size=32),
            MathTex(r"D_x = (5)(-1) - (1)(1) = -6", font_size=32),
            MathTex(r"D_y = (1)(1) - (1)(5) = -4", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(sys_tex, DOWN, buff=0.45)
        self.play(Write(cal[0]), run_time=0.65)
        self.play(Write(cal[1]), run_time=0.65)
        self.play(Write(cal[2]), run_time=0.65)
        self.wait(d[6] - 0.65 * 3 - 0.55)

        self.play(FadeOut(cal), run_time=0.55)
        sol = MathTex(
            r"x = \frac{-6}{-2} = 3, \quad y = \frac{-4}{-2} = 2",
            font_size=34,
        ).next_to(sys_tex, DOWN, buff=0.5)
        self.play(Write(sol), run_time=0.85)
        self.wait(d[7] - 0.85 - 0.55)

        self.play(FadeOut(sol), run_time=0.55)
        ext = Text("Same idea for 3×3 with larger determinants", font_size=26)
        self.play(FadeIn(ext), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.55)

        self.play(FadeOut(ext), run_time=0.55)
        warn = Text("If D = 0, do not divide — rule does not apply", font_size=26, color=RED)
        warn.to_edge(DOWN)
        self.play(Write(warn), run_time=0.75)
        self.wait(d[9] - 0.75 - 0.55)

        self.play(FadeOut(warn), FadeOut(sys_tex), run_time=0.55)
        self.wait(0.5)
