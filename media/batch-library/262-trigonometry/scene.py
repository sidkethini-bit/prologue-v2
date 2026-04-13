from manim import *


class TrigIdentityVerifyScene(Scene):
    D = [7.95, 6.9, 6.75, 6.9, 8.17, 7.5, 6.45, 8.25, 7.5, 6.9]

    def construct(self):
        d = self.D
        fs = 34
        ctr = UP * 0.35

        title = Text("Verify a trig identity", font_size=38, color=BLUE)
        claim = MathTex(r"\tan^2 x + 1 = \sec^2 x", font_size=36, color=YELLOW).next_to(title, DOWN, buff=0.35)
        self.play(Write(title), run_time=0.5)
        self.play(FadeIn(claim), run_time=0.5)
        self.wait(d[0] - 1.0)

        self.play(FadeOut(claim), title.animate.scale(0.55).to_edge(UP), run_time=0.5)
        lhs = MathTex(r"\tan^2 x + 1", font_size=fs).move_to(ctr)
        self.play(Write(lhs), run_time=0.5)
        self.wait(d[1] - 1.0)

        m1 = MathTex(r"\frac{\sin^2 x}{\cos^2 x} + 1", font_size=fs).move_to(ctr)
        self.play(ReplacementTransform(lhs, m1), run_time=0.5)
        self.wait(d[2] - 0.5)

        m2 = MathTex(r"\frac{\sin^2 x}{\cos^2 x} + \frac{\cos^2 x}{\cos^2 x}", font_size=fs - 2).move_to(ctr)
        self.play(ReplacementTransform(m1, m2), run_time=0.5)
        self.wait(d[3] - 0.5)

        m3 = MathTex(r"\frac{\sin^2 x + \cos^2 x}{\cos^2 x}", font_size=fs - 2).move_to(ctr)
        self.play(ReplacementTransform(m2, m3), run_time=0.5)
        self.wait(d[4] - 0.5)

        m4 = MathTex(r"\frac{1}{\cos^2 x}", font_size=fs).move_to(ctr)
        self.play(ReplacementTransform(m3, m4), run_time=0.5)
        self.wait(d[5] - 0.5)

        m5 = MathTex(r"\sec^2 x", font_size=fs).move_to(ctr)
        self.play(ReplacementTransform(m4, m5), run_time=0.5)
        rhs = MathTex(r"=\sec^2 x", font_size=fs, color=GREEN).next_to(m5, RIGHT, buff=0.25)
        self.play(FadeIn(rhs), run_time=0.5)
        self.wait(d[6] - 1.0)

        self.play(FadeOut(rhs), run_time=0.5)
        note = Text("Valid where cos x is not zero", font_size=28).next_to(m5, DOWN, buff=0.5)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(d[7] - 1.0)

        self.play(FadeOut(note), run_time=0.5)
        pat = Text("Common denominators link tangents and secants", font_size=26).next_to(m5, DOWN, buff=0.45)
        self.play(FadeIn(pat), run_time=0.5)
        self.wait(d[8] - 1.0)

        self.play(FadeOut(title), FadeOut(m5), FadeOut(pat), run_time=0.5)
        self.wait(d[9] - 1.0)
        self.wait(0.5)
