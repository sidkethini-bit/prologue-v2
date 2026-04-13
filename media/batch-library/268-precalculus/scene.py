from manim import *


class PartialFractionsScene(Scene):
    D = [8.856, 8.736, 7.848, 8.136, 6.552, 7.608, 6.768, 7.344, 7.608, 6.408]

    def construct(self):
        d = self.D
        title = Text("Partial fraction decomposition", font_size=38, color=BLUE)
        self.play(Write(title), run_time=0.8)
        self.wait(d[0] - 0.8)
        self.wait(0.65)

        self.play(title.animate.scale(0.5).to_edge(UP), run_time=0.5)
        cond = Text("Proper rational: deg top < deg bottom; factor denominator", font_size=26).next_to(title, DOWN, buff=0.12)
        self.play(FadeIn(cond), run_time=0.7)
        self.wait(d[1] - 0.5 - 0.7)
        self.wait(0.65)

        self.play(FadeOut(cond), run_time=0.5)
        fac = MathTex(r"(x-1)(x+2)", font_size=40, color=YELLOW).move_to(ORIGIN + UP * 0.5)
        self.play(Write(fac), run_time=0.7)
        self.wait(d[2] - 0.5 - 0.7)
        self.wait(0.65)

        self.play(fac.animate.scale(0.75).to_edge(LEFT, buff=0.45).shift(UP * 0.2), run_time=0.6)
        each = MathTex(r"\frac{A}{x-1}+\frac{B}{x+2}", font_size=36, color=GREEN).next_to(fac, RIGHT, buff=0.35)
        self.play(Write(each), run_time=0.8)
        self.wait(d[3] - 0.6 - 0.8)
        self.wait(0.65)

        self.play(FadeOut(each), run_time=0.5)
        ex = MathTex(
            r"\frac{3x+5}{(x-1)(x+2)}=\frac{A}{x-1}+\frac{B}{x+2}",
            font_size=34,
        ).move_to(DOWN * 0.15)
        self.play(Write(ex), run_time=0.9)
        self.wait(d[4] - 0.5 - 0.9)
        self.wait(0.65)

        self.play(FadeOut(fac), run_time=0.5)
        clr = MathTex(r"3x+5=A(x+2)+B(x-1)", font_size=34).move_to(UP * 0.35)
        self.play(Write(clr), run_time=0.8)
        self.wait(d[5] - 0.5 - 0.8)
        self.wait(0.65)

        self.play(FadeOut(clr), FadeOut(ex), run_time=0.5)
        plug = MathTex(r"x=1 \Rightarrow A=\tfrac{8}{3},\quad x=-2 \Rightarrow B=\tfrac{1}{3}", font_size=30).move_to(
            ORIGIN
        )
        self.play(Write(plug), run_time=0.85)
        self.wait(d[6] - 0.5 - 0.85)
        self.wait(0.65)

        self.play(FadeOut(plug), run_time=0.5)
        alt = Text("Or expand and match coefficients of x and constants", font_size=26).move_to(ORIGIN)
        self.play(FadeIn(alt), run_time=0.65)
        self.wait(d[7] - 0.5 - 0.65)
        self.wait(0.65)

        self.play(FadeOut(alt), run_time=0.5)
        use = MathTex(
            r"\int \frac{3x+5}{(x-1)(x+2)}\,dx=\frac{8}{3}\ln|x-1|+\frac{1}{3}\ln|x+2|+C",
            font_size=26,
        ).move_to(ORIGIN)
        self.play(Write(use), run_time=0.9)
        self.wait(d[8] - 0.5 - 0.9)
        self.wait(0.65)

        self.play(FadeOut(use), run_time=0.5)
        key = Text("Split, then handle each simple denominator separately", font_size=28, color=TEAL).move_to(ORIGIN)
        self.play(FadeIn(key), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(FadeOut(title), FadeOut(key), run_time=0.5)
        self.wait(0.5)
