from manim import *


class RemainderTheorem87Scene(Scene):
    D = [7.33, 7.92, 6.8, 6.73, 6.73, 7.62, 7.17, 7.33, 7.1, 6.5]

    def construct(self):
        d = self.D

        title = Text("Remainder Theorem", font_size=42, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.7).to_edge(UP), run_time=0.65)
        div = MathTex(r"f(x) = (x-c)\,q(x) + r", font_size=38).shift(UP * 1.0)
        note = Text("r is a constant remainder", font_size=26).next_to(div, DOWN, buff=0.35)
        self.play(Write(div), run_time=0.65)
        self.play(FadeIn(note), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65 - 0.65)

        self.play(FadeOut(note), run_time=0.5)
        sub = MathTex(r"x=c:\quad (c-c)\,q(c) + r = r", font_size=34).shift(UP * 0.2)
        self.play(Write(sub), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.5)

        self.play(FadeOut(sub), run_time=0.5)
        key = MathTex(r"f(c) = r", font_size=44, color=YELLOW).shift(UP * 0.35)
        self.play(Write(key), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.5)

        self.play(key.animate.shift(UP * 0.5), run_time=0.5)
        explain = Text("Remainder after ÷ (x−c) equals f(c)", font_size=28).shift(DOWN * 0.5)
        self.play(Write(explain), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.5)

        self.play(FadeOut(explain), run_time=0.5)
        ex = MathTex(r"\text{Divide by }(x-2)\Rightarrow \text{remainder}=f(2)", font_size=30).shift(DOWN * 0.6)
        self.play(Write(ex), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.5)

        self.play(FadeOut(ex), run_time=0.5)
        check = Text("Synthetic division ↔ plug in x = c", font_size=28).shift(DOWN * 0.55)
        self.play(FadeIn(check), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(check), run_time=0.5)
        fac = MathTex(r"f(c)=0 \Rightarrow (x-c)\text{ is a factor}", font_size=32, color=GREEN).shift(DOWN * 0.55)
        self.play(Write(fac), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(fac), run_time=0.5)
        short = Text("Skip full division when you only need r or a factor test", font_size=26).shift(DOWN * 0.55)
        self.play(Write(short), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(short), FadeOut(key), FadeOut(div), run_time=0.5)
        bridge = Text("Division remainder ⇔ single evaluation f(c)", font_size=30)
        self.play(Write(bridge), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(FadeOut(bridge), FadeOut(title), run_time=0.5)
        self.wait(0.5)
