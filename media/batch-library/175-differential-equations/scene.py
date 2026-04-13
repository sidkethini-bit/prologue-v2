from manim import *

class SeparationVariablesScene(Scene):
    D = [9.24, 9.34, 9.84, 9.51, 9.39, 10.06, 9.75, 9.58, 8.38, 8.28]
    def construct(self):
        d = self.D
        title = Text("Separation of variables", font_size=38, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        self.wait(d[0] - 0.55)

        m0 = MathTex(r"\frac{dy}{dx} = \frac{g(x)}{h(y)}", font_size=34).shift(UP * 0.9)
        self.play(Write(m0), run_time=0.6)
        self.wait(d[1] - 0.6)

        m1 = MathTex(r"h(y)\,dy = g(x)\,dx", font_size=34).shift(UP * 0.9)
        self.play(Transform(m0, m1), run_time=0.65)
        self.wait(d[2] - 0.65)

        m2 = MathTex(r"\int h(y)\,dy = \int g(x)\,dx", font_size=32).shift(UP * 0.9)
        self.play(Transform(m0, m2), run_time=0.65)
        self.wait(d[3] - 0.65)

        box = SurroundingRectangle(m0, color=TEAL, buff=0.18)
        self.play(Create(box), run_time=0.55)
        self.wait(d[4] - 0.55)

        cnote = MathTex(r"+\,C \text{ after both sides}", font_size=28).next_to(m0, DOWN, buff=0.45)
        self.play(Write(cnote), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(cnote), FadeOut(box), run_time=0.5)
        m3 = MathTex(r"\text{Solve for } y(x) \text{ or implicit } F(x,y)=0", font_size=28).shift(UP * 0.2)
        self.play(Transform(m0, m3), run_time=0.65)
        self.wait(d[6] - 0.65)

        warn = Text("Watch divisions and log domains", font_size=26, color=RED).to_edge(DOWN)
        self.play(FadeIn(warn), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(warn), run_time=0.5)
        ivp = Text("Initial data fixes the constant C", font_size=28).shift(DOWN * 1.2)
        self.play(FadeIn(ivp), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(FadeOut(title), FadeOut(m0), FadeOut(ivp), run_time=0.55)
        fin = Text("Separate, integrate each side, then algebra", font_size=30).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
