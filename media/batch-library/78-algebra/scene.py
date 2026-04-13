from manim import *


class PolynomialLongDivisionScene(Scene):
    D = [8.19, 8.67, 8.69, 6.03, 8.07, 7.49, 7.13, 6.94, 7.39, 8.09]

    def construct(self):
        d = self.D
        title = Text("Polynomial long division", font_size=36, color=BLUE)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(FadeOut(title), run_time=0.5)
        setup = VGroup(
            MathTex(r"x^2+3x+2", font_size=36),
            Text("by", font_size=28),
            MathTex(r"x+1", font_size=36),
        ).arrange(RIGHT, buff=0.35).shift(UP * 1.0)
        self.play(Write(setup), run_time=1.25)
        self.wait(d[1] - 1.75)

        step1 = MathTex(r"\frac{x^2}{x}=x", font_size=34, color=YELLOW).shift(UP * 0.15)
        row = MathTex(r"x\cdot(x+1)=x^2+x", font_size=30).next_to(step1, DOWN, buff=0.4)
        self.play(Write(step1), FadeIn(row, shift=UP), run_time=1.0)
        self.wait(d[2] - 1.0)

        sub = MathTex(r"(x^2+3x+2)-(x^2+x)=2x+2", font_size=28, color=GREEN).next_to(row, DOWN, buff=0.35)
        line = Line(row.get_left() + DOWN * 0.2, row.get_right() + DOWN * 0.2, stroke_width=2)
        self.play(Create(line), Write(sub), run_time=1.0)
        self.wait(d[3] - 1.0)

        step2 = MathTex(r"\frac{2x}{x}=2", font_size=34, color=YELLOW).next_to(sub, DOWN, buff=0.4)
        row2 = MathTex(r"2(x+1)=2x+2", font_size=30).next_to(step2, DOWN, buff=0.35)
        self.play(Write(step2), FadeIn(row2, shift=UP), run_time=1.0)
        self.wait(d[4] - 1.0)

        line2 = Line(sub.get_left() + DOWN * 0.15, sub.get_right() + DOWN * 0.15, stroke_width=2)
        rem = MathTex(r"\text{remainder}=0", font_size=32, color=RED).next_to(row2, DOWN, buff=0.4)
        self.play(Create(line2), Write(rem), run_time=1.0)
        self.wait(d[5] - 1.0)

        ans = MathTex(r"\text{quotient}=x+2", font_size=34).to_edge(DOWN, buff=0.55)
        self.play(Write(ans), run_time=1.0)
        self.wait(d[6] - 1.0)

        order = Text("Descending powers in each column", font_size=28).next_to(ans, UP, buff=0.35)
        self.play(FadeIn(order), run_time=0.75)
        self.wait(d[7] - 0.75)

        self.play(FadeOut(order), run_time=0.5)
        miss = MathTex(r"x^3+0x^2+\cdots", font_size=28, color=GRAY).next_to(ans, UP, buff=0.35)
        self.play(FadeIn(miss), run_time=0.75)
        self.wait(d[8] - 1.25)

        self.play(FadeOut(miss), run_time=0.5)
        chk = MathTex(r"(x+1)(x+2)=x^2+3x+2", font_size=28).next_to(ans, UP, buff=0.35)
        self.play(Write(chk), run_time=1.0)
        self.wait(d[9] - 1.0)

        self.play(
            FadeOut(chk),
            FadeOut(ans),
            FadeOut(rem),
            FadeOut(line2),
            FadeOut(row2),
            FadeOut(step2),
            FadeOut(line),
            FadeOut(sub),
            FadeOut(row),
            FadeOut(step1),
            FadeOut(setup),
            run_time=0.5,
        )
        self.wait(0.5)
