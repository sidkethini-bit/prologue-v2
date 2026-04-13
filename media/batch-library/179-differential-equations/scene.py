from manim import *

class VariationParametersScene(Scene):
    D = [9.65, 10.37, 9.34, 9.60, 8.76, 9.12, 9.39, 8.35, 9.51, 7.08]
    def construct(self):
        d = self.D
        title = Text("Variation of parameters", font_size=38, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        self.wait(d[0] - 0.55)

        yc = MathTex(r"y_c = c_1 y_1 + c_2 y_2", font_size=34).shift(UP * 0.85)
        self.play(Write(yc), run_time=0.55)
        self.wait(d[1] - 0.55)

        yp = MathTex(r"y_p = c_1(x) y_1 + c_2(x) y_2", font_size=34).shift(UP * 0.85)
        self.play(Transform(yc, yp), run_time=0.65)
        self.wait(d[2] - 0.65)

        br = Brace(yc, direction=DOWN, color=WHITE)
        bt = Text("coefficients become functions", font_size=24).next_to(br, DOWN, buff=0.12)
        self.play(GrowFromCenter(br), FadeIn(bt), run_time=0.6)
        self.wait(d[3] - 0.6)

        self.play(FadeOut(br), FadeOut(bt), run_time=0.5)
        wr = MathTex(r"\text{Solve for } c_1', c_2' \text{ using Wronskian}", font_size=26).shift(DOWN * 0.8)
        self.play(Write(wr), run_time=0.6)
        self.wait(d[4] - 0.6)

        self.play(FadeOut(wr), run_time=0.5)
        intg = MathTex(r"c_i(x) = \int c_i'(x)\,dx", font_size=30).shift(DOWN * 0.5)
        self.play(Write(intg), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(intg), run_time=0.5)
        wide = Text("Works for any forcing if y1, y2 are known", font_size=26).to_edge(DOWN)
        self.play(FadeIn(wide), run_time=0.55)
        self.wait(d[6] - 0.55)

        self.play(FadeOut(wide), run_time=0.5)
        cmp_ = Text("Heavier integrals than undetermined coefficients", font_size=24).shift(DOWN * 2.2)
        self.play(FadeIn(cmp_), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(cmp_), run_time=0.5)
        self.play(Indicate(yc, scale_factor=1.03), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(FadeOut(title), FadeOut(yc), run_time=0.55)
        fin = Text("Vary constants into functions to absorb the load", font_size=28).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
