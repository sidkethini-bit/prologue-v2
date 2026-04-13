from manim import *
import numpy as np


class GenScene30(Scene):
    def construct(self):
        D = [7.22, 5.35, 6.6, 5.37, 6.62, 6.76, 7.32, 6.81] * 8
        i = 0
        title = Text("Cylinder Volume: Stacking Circles", font_size=28, color=GOLD).to_edge(UP)
        rt = 1.0
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        r = 1.0
        base = Ellipse(width=2 * r, height=0.45, color=BLUE, stroke_width=2).shift(DOWN * 0.35)
        rl = MathTex("r", font_size=26, color=BLUE).next_to(base, DOWN, buff=0.12)
        cap = Text("Base is a circle of radius r (side view as an ellipse)", font_size=22).shift(UP * 1.55)
        main = VGroup(base, rl, cap)
        rt = 1.5
        self.play(Create(base), Write(rl), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        slices = VGroup()
        h = 1.35
        n = 6
        for k in range(n):
            y = -0.9 + k * (h / n)
            el = Ellipse(width=2 * r, height=0.38, color=TEAL, stroke_width=2, fill_opacity=0.12, fill_color=TEAL).shift(UP * y)
            slices.add(el)
        cap = Text("Stack many parallel circular slices of thickness Δh", font_size=22).shift(UP * 1.55)
        main = VGroup(slices, cap)
        rt = 1.55
        self.play(LaggedStart(*[FadeIn(s) for s in slices], lag_ratio=0.12), FadeIn(cap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        side = Rectangle(width=2 * r, height=h, stroke_color=WHITE, stroke_width=2, fill_opacity=0.08, fill_color=GRAY).shift(UP * (-0.25))
        top = Ellipse(width=2 * r, height=0.45, color=BLUE, stroke_width=2).shift(UP * (side.get_top()[1] - 0.05))
        bot = Ellipse(width=2 * r, height=0.45, color=BLUE, stroke_width=2).shift(UP * (side.get_bottom()[1] + 0.05))
        hl = MathTex("h", font_size=26).next_to(side, RIGHT, buff=0.12)
        cap = Text("Side view: prism with circular bases and height h", font_size=22).shift(UP * 1.55)
        main = VGroup(side, top, bot, hl, cap)
        rt = 1.6
        self.play(FadeIn(side), Create(top), Create(bot), Write(hl), FadeIn(cap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        f1 = MathTex(r"A_{\text{slice}}=\pi r^2", font_size=30).shift(UP * 0.35)
        cap = Text("Every horizontal slice has the same area", font_size=22).shift(DOWN * 1.9)
        main = VGroup(f1, cap)
        rt = 1.25
        self.play(Write(f1), FadeIn(cap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        f2 = MathTex(r"V = (\pi r^2)\cdot h", font_size=32).shift(UP * 0.25)
        cap = Text("Volume = slice area × total height", font_size=22).shift(DOWN * 1.9)
        main = VGroup(f2, cap)
        rt = 1.25
        self.play(Write(f2), FadeIn(cap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        t = Text("Prism: uniform cross-section; calculus: ∫πr² dh from 0 to h", font_size=22).shift(UP * 0.05)
        main = VGroup(t)
        rt = 1.15
        self.play(FadeIn(t), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.5
        self.play(FadeOut(VGroup(title, main)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text("A right cylinder stacks identical circular slices of area πr²,\nso volume is πr²h.", font_size=22).next_to(kt, DOWN, buff=0.3)
        rt = 1.05
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
