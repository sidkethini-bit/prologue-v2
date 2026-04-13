from manim import *


class LogDiff271Scene(Scene):
    D = [7.11, 7.95, 5.81, 5.93, 7.13, 5.81, 6.91, 6.65, 7.49, 7.73]

    def construct(self):
        d = self.D

        title = Text("Logarithmic differentiation", font_size=40, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(title.animate.scale(0.78).to_edge(UP), run_time=0.55)
        step1 = MathTex(r"\ln(ab)=\ln a+\ln b", font_size=36).shift(UP * 0.85)
        self.play(Write(step1), run_time=0.65)
        self.wait(d[1] - 0.55 - 0.65)

        self.play(FadeOut(step1), run_time=0.5)
        step2 = MathTex(r"\ln(a^k)=k\ln a", font_size=36).shift(UP * 0.85)
        self.play(Write(step2), run_time=0.65)
        self.wait(d[2] - 0.5 - 0.65)

        self.play(FadeOut(step2), run_time=0.5)
        step3 = MathTex(r"\ln\!\left(\frac{a}{b}\right)=\ln a-\ln b", font_size=34).shift(UP * 0.85)
        self.play(Write(step3), run_time=0.65)
        self.wait(d[3] - 0.5 - 0.65)

        self.play(FadeOut(step3), run_time=0.5)
        step4 = MathTex(r"\ln y \ \Rightarrow\ \frac{d}{dx}\ln y=\frac{y'}{y}", font_size=32).shift(UP * 0.55)
        self.play(Write(step4), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.65)

        self.play(FadeOut(step4), run_time=0.5)
        step5 = MathTex(r"\frac{d}{dx}\ln y=\frac{y'}{y}", font_size=38, color=YELLOW).shift(UP * 0.45)
        self.play(Write(step5), run_time=0.65)
        self.wait(d[5] - 0.5 - 0.65)

        self.play(FadeOut(step5), run_time=0.5)
        step6 = MathTex(r"y'=y\cdot(\cdots)", font_size=36, color=GREEN).shift(UP * 0.45)
        self.play(Write(step6), run_time=0.65)
        self.wait(d[6] - 0.5 - 0.65)

        self.play(FadeOut(step6), run_time=0.5)
        step7 = Text("Avoids huge quotient rules on big products", font_size=28).shift(UP * 0.35)
        self.play(FadeIn(step7), run_time=0.65)
        self.wait(d[7] - 0.5 - 0.65)

        self.play(FadeOut(step7), run_time=0.5)
        step8 = MathTex(r"y=f(x)^{g(x)}\ \text{via}\ \ln y=g\ln f", font_size=30).shift(UP * 0.35)
        self.play(Write(step8), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(step8), run_time=0.5)
        step9 = Text("Turn products and powers into sums before differentiating", font_size=26).shift(UP * 0.35)
        self.play(FadeIn(step9), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(FadeOut(step9), FadeOut(title), run_time=0.65)
        self.wait(0.5)
