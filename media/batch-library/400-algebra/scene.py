from manim import *


class EliminationMethodScene(Scene):
    D = [6.674, 6.314, 5.762, 6.578, 6.242, 6.746, 6.482, 6.386, 7.01, 6.554]

    def construct(self):
        d = self.D

        t0 = Text("Elimination: add equations smartly", font_size=32, color=BLUE).to_edge(UP)
        self.play(Write(t0), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(t0.animate.scale(0.78).to_edge(UP), run_time=0.55)
        a1 = MathTex(r"2x + y = 7", font_size=36, color=YELLOW).shift(UP * 0.75)
        a2 = MathTex(r"3x - 2y = 0", font_size=36, color=GREEN).shift(UP * 0.05)
        self.play(Write(a1), Write(a2), run_time=0.85)
        self.wait(d[1] - 0.55 - 0.85)

        m1 = MathTex(r"\times 2:\quad 4x + 2y = 14", font_size=32, color=YELLOW).shift(DOWN * 0.65)
        m2 = MathTex(r"\times 1:\quad 3x - 2y = 0", font_size=32, color=GREEN).shift(DOWN * 1.35)
        self.play(Write(m1), run_time=0.65)
        self.play(Write(m2), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.65)

        self.play(Indicate(m1[0][8:], color=RED, scale_factor=1.08), Indicate(m2[0][8:], color=RED, scale_factor=1.08), run_time=0.7)
        plus = Text("Add left + add right", font_size=26, color=WHITE).to_edge(DOWN).shift(UP * 0.55)
        self.play(FadeIn(plus), run_time=0.55)
        self.wait(d[3] - 0.7 - 0.55)

        self.play(FadeOut(plus), run_time=0.45)
        sumeq = MathTex(r"7x = 14", font_size=34, color=GOLD).shift(DOWN * 2.15)
        self.play(Write(sumeq), run_time=0.75)
        self.wait(d[4] - 0.45 - 0.75)

        yval = MathTex(r"x = 2,\quad y = 3", font_size=32).shift(DOWN * 2.85)
        self.play(Write(yval), run_time=0.85)
        self.wait(d[5] - 0.85)

        self.play(FadeOut(yval), FadeOut(sumeq), FadeOut(m1), FadeOut(m2), run_time=0.5)
        back = MathTex(r"\text{substitute back for } x", font_size=30, color=TEAL).shift(DOWN * 0.9)
        self.play(Write(back), run_time=0.65)
        self.wait(d[6] - 0.5 - 0.65)

        self.play(FadeOut(back), run_time=0.45)
        shop = Text("Scale rows so opposite coefficients cancel", font_size=24, color=ORANGE).to_edge(DOWN).shift(UP * 0.45)
        self.play(FadeIn(shop), run_time=0.6)
        self.wait(d[7] - 0.45 - 0.6)

        self.play(FadeOut(shop), run_time=0.45)
        legal = Text("Multiplying a whole equation keeps balance", font_size=24).to_edge(DOWN).shift(UP * 0.45)
        self.play(Write(legal), run_time=0.65)
        self.wait(d[8] - 0.45 - 0.65)

        self.play(FadeOut(legal), run_time=0.45)
        same = Text("Same intersection as substitution", font_size=26, color=GREEN).to_edge(DOWN).shift(UP * 0.45)
        self.play(FadeIn(same), run_time=0.55)
        self.wait(d[9] - 0.45 - 0.55 - 0.55 - 0.5)

        self.play(
            FadeOut(same),
            FadeOut(t0),
            FadeOut(a1),
            FadeOut(a2),
            run_time=0.55,
        )
        self.wait(0.5)
