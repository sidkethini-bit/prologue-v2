from manim import *


class SubstitutionMethodScene(Scene):
    D = [6.89, 5.93, 6.074, 5.93, 6.026, 5.618, 6.41, 6.338, 5.978, 6.314]

    def construct(self):
        d = self.D

        t0 = Text("Substitution method", font_size=36, color=BLUE).to_edge(UP)
        self.play(Write(t0), run_time=0.7)
        self.wait(d[0] - 0.7)

        self.play(t0.animate.scale(0.8).to_edge(UP), run_time=0.5)
        e1 = MathTex(r"y = 2x - 1", font_size=38, color=YELLOW).shift(UP * 0.9)
        e2 = MathTex(r"x + y = 5", font_size=38, color=GREEN).shift(UP * 0.15)
        self.play(Write(e1), Write(e2), run_time=0.85)
        self.wait(d[1] - 0.5 - 0.85)

        box1 = SurroundingRectangle(e1, color=YELLOW, buff=0.12)
        self.play(Create(box1), run_time=0.55)
        self.wait(d[2] - 0.55)

        self.play(FadeOut(box1), run_time=0.45)
        sub = MathTex(r"x + (2x - 1) = 5", font_size=36, color=WHITE).shift(DOWN * 0.55)
        self.play(Write(sub), run_time=0.8)
        self.wait(d[3] - 0.45 - 0.8)

        simp = MathTex(r"3x = 6", font_size=36).shift(DOWN * 1.25)
        self.play(Write(simp), run_time=0.65)
        self.wait(d[4] - 0.65)

        xs = MathTex(r"x = 2", font_size=38, color=GOLD).shift(DOWN * 1.95)
        self.play(Write(xs), run_time=0.6)
        self.wait(d[5] - 0.6)

        self.play(Indicate(e1, color=YELLOW, scale_factor=1.05), run_time=0.55)
        ys = MathTex(r"y = 2(2) - 1 = 3", font_size=34, color=ORANGE).shift(DOWN * 2.65)
        self.play(Write(ys), run_time=0.75)
        self.wait(d[6] - 0.55 - 0.75)

        pair = MathTex(r"(2,\,3)", font_size=40, color=GOLD).to_edge(DOWN).shift(UP * 0.5)
        self.play(FadeIn(pair), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(pair), run_time=0.45)
        chk = Text("Replace → one variable → back-substitute", font_size=24, color=TEAL).to_edge(DOWN).shift(UP * 0.45)
        self.play(Write(chk), run_time=0.65)
        self.wait(d[8] - 0.45 - 0.65)

        self.play(FadeOut(chk), run_time=0.45)
        plug = Text("Plug into originals to verify", font_size=26, color=GREEN).to_edge(DOWN).shift(UP * 0.45)
        self.play(FadeIn(plug), run_time=0.6)
        self.wait(d[9] - 0.45 - 0.6 - 0.55 - 0.5)

        self.play(
            FadeOut(plug),
            FadeOut(t0),
            FadeOut(e1),
            FadeOut(e2),
            FadeOut(sub),
            FadeOut(simp),
            FadeOut(xs),
            FadeOut(ys),
            run_time=0.55,
        )
        self.wait(0.5)
