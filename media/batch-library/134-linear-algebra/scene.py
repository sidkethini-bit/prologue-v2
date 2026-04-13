from manim import *


class Augmented134Scene(Scene):
    D = [7.78, 7.03, 7.47, 6.72, 6.72, 6.55, 7.03, 6.87, 6.41, 7.83]

    def construct(self):
        d = self.D
        u = 0.0
        title = Text("Augmented matrix and back-substitution", font_size=32, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        m1 = MathTex(r"\left[\begin{array}{cc|c}1&2&3\\2&5&9\end{array}\right]", font_size=36).shift(UP * 0.35)
        self.play(Write(m1), run_time=0.65)
        u += 0.65
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        m2 = MathTex(r"\left[\begin{array}{cc|c}1&2&3\\0&1&3\end{array}\right]", font_size=36).shift(UP * 0.35)
        self.play(ReplacementTransform(m1, m2), run_time=0.7)
        u += 0.7
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        z = MathTex(r"x_2=3", font_size=34, color=YELLOW).shift(DOWN * 1.35)
        self.play(Write(z), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        z2 = MathTex(r"x_1+2x_2=3 \Rightarrow x_1=-3", font_size=30).next_to(z, DOWN, buff=0.35)
        self.play(Write(z2), run_time=0.65)
        u += 0.65
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        self.play(FadeOut(z2), run_time=0.5)
        u += 0.5
        ex = Text("Substitute upward: each row isolates the next unknown", font_size=24).shift(DOWN * 2.35)
        self.play(FadeIn(ex), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        self.play(FadeOut(ex), run_time=0.5)
        u += 0.5
        m3 = MathTex(r"\left[\begin{array}{cc|c}1&0&-3\\0&1&3\end{array}\right]", font_size=36).shift(UP * 0.35)
        self.play(ReplacementTransform(m2, m3), run_time=0.7)
        u += 0.7
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        bar = Text("The bar tracks how right-hand constants transform with the rows", font_size=22).shift(DOWN * 2.35)
        self.play(Write(bar), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(bar), run_time=0.5)
        u += 0.5
        sc = Text("Same steps scale to many variables where sketches fail", font_size=24).shift(DOWN * 2.35)
        self.play(FadeIn(sc), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(sc), FadeOut(z), run_time=0.5)
        u += 0.5
        fin = MathTex(r"Ax=b \text{ solved by }[A\,|\,b]\text{ elimination}", font_size=28).shift(DOWN * 2.35)
        self.play(Write(fin), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(FadeOut(fin), FadeOut(m3), FadeOut(title), run_time=0.55)
        self.wait(0.5)
