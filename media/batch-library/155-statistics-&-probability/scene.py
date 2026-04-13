from manim import *


class ChiSquaredScene(Scene):
    D = [7.33, 6.35, 7.62, 7.33, 7.4, 6.88, 7.4, 7.4, 5.67, 8.0]

    def construct(self):
        d = self.D
        obs = [42, 35, 23]
        exp = [40, 40, 20]
        bc_o = BarChart(
            [float(x) / 50 for x in obs],
            bar_names=["A", "B", "C"],
            y_range=[0, 1.0, 0.2],
            x_length=4.5,
            y_length=2.6,
        ).shift(LEFT * 2.4 + DOWN * 0.1)
        bc_e = BarChart(
            [float(x) / 50 for x in exp],
            bar_names=["A", "B", "C"],
            y_range=[0, 1.0, 0.2],
            x_length=4.5,
            y_length=2.6,
        ).shift(RIGHT * 2.4 + DOWN * 0.1)
        lo = Text("Observed", font_size=26, color=BLUE).next_to(bc_o, UP, buff=0.2)
        le = Text("Expected (model)", font_size=26, color=GREEN).next_to(bc_e, UP, buff=0.2)

        t0 = Text("Chi-squared: observed vs expected counts", font_size=32, color=GOLD).to_edge(UP, buff=0.26)
        self.play(Write(t0), run_time=0.95)
        self.wait(max(0.0, d[0] - 0.95))

        self.play(Create(bc_o), FadeIn(lo), run_time=0.9)
        self.wait(max(0.0, d[1] - 0.9))

        self.play(Create(bc_e), FadeIn(le), run_time=0.9)
        self.wait(max(0.0, d[2] - 0.9))

        diff = MathTex(r"(O-E)^2", font_size=34, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(Write(diff), run_time=0.8)
        self.wait(max(0.0, d[3] - 0.8))
        self.play(FadeOut(diff), run_time=0.5)

        div = MathTex(r"\frac{(O-E)^2}{E}", font_size=34, color=ORANGE).to_edge(DOWN, buff=0.35)
        self.play(Write(div), run_time=0.85)
        self.wait(max(0.0, d[4] - 0.85))
        self.play(FadeOut(div), run_time=0.5)

        chi = MathTex(r"\chi^2=\sum\frac{(O-E)^2}{E}", font_size=32, color=MAROON_B).to_edge(DOWN, buff=0.32)
        self.play(Write(chi), run_time=0.95)
        self.wait(max(0.0, d[5] - 0.95))
        self.play(FadeOut(chi), run_time=0.5)

        big = Text("Larger χ² ⇒ stronger mismatch with the model", font_size=24, color=RED).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(big), run_time=0.75)
        self.wait(max(0.0, d[6] - 0.75))
        self.play(FadeOut(big), run_time=0.5)

        tail = Text("Right-tail surprise ⇒ doubt the null model", font_size=24, color=TEAL).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(tail), run_time=0.72)
        self.wait(max(0.0, d[7] - 0.72))
        self.play(FadeOut(tail), run_time=0.5)

        small = Text("Small χ² ⇒ gaps look like ordinary noise", font_size=24, color=GREEN).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(small), run_time=0.72)
        self.wait(max(0.0, d[8] - 0.72))
        self.play(FadeOut(small), run_time=0.5)

        fin = Text("Bars side by side show category-by-category tension", font_size=22, color=WHITE).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(fin), run_time=0.8)
        self.wait(max(0.0, d[9] - 0.8))

        self.play(FadeOut(t0), FadeOut(bc_o), FadeOut(bc_e), FadeOut(lo), FadeOut(le), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
