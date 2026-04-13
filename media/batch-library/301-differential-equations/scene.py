from manim import *

class ExactDEScene(Scene):
    D = [9.41, 9.31, 9.12, 8.95, 8.67, 8.79, 7.83, 8.52, 8.50, 6.12]
    def construct(self):
        d = self.D
        title = Text("Exact differential equations", font_size=36, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        self.wait(d[0] - 0.55)

        form = MathTex(r"M\,dx + N\,dy = 0", font_size=36).shift(UP * 0.85)
        self.play(Write(form), run_time=0.55)
        self.wait(d[1] - 0.55)

        test = MathTex(r"\frac{\partial M}{\partial y} = \frac{\partial N}{\partial x}", font_size=32).shift(UP * 0.15)
        self.play(Write(test), run_time=0.6)
        self.wait(d[2] - 0.6)

        self.play(FadeOut(test), run_time=0.5)
        pot = MathTex(r"\exists F:\ dF = M\,dx + N\,dy", font_size=30).shift(UP * 0.15)
        self.play(Write(pot), run_time=0.55)
        self.wait(d[3] - 0.55)

        self.play(FadeOut(pot), run_time=0.5)
        st1 = MathTex(r"F = \int M\,dx + h(y)", font_size=30).shift(UP * 0.2)
        self.play(Write(st1), run_time=0.55)
        self.wait(d[4] - 0.55)

        self.play(FadeOut(st1), run_time=0.5)
        st2 = MathTex(r"\partial F/\partial y = N \Rightarrow h'(y)", font_size=28).shift(UP * 0.2)
        self.play(Write(st2), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(st2), run_time=0.5)
        lev = MathTex(r"F(x,y) = C \text{ gives solution curves}", font_size=28).shift(UP * 0.2)
        self.play(Write(lev), run_time=0.55)
        self.wait(d[6] - 0.55)

        self.play(FadeOut(lev), run_time=0.5)
        dom = Text("Need a simply connected domain for the test", font_size=24).to_edge(DOWN)
        self.play(FadeIn(dom), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(dom), run_time=0.5)
        phys = Text("Same idea as conservative fields in vector calculus", font_size=24).shift(DOWN * 2.25)
        self.play(FadeIn(phys), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(FadeOut(title), FadeOut(form), FadeOut(phys), run_time=0.55)
        fin = Text("Check mixed partials, build F, read level sets", font_size=28).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
