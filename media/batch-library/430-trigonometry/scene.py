from manim import *
import numpy as np


class TrigPeriodStretchScene(Scene):
    D = [7.72, 5.85, 6.3, 8.17, 6.45, 5.7, 6.67, 7.12, 8.4, 6.75]

    def construct(self):
        d = self.D
        ax = Axes(
            x_range=[-0.2, 6.8, PI / 2],
            y_range=[-1.45, 1.45, 0.5],
            x_length=10,
            y_length=3.5,
            axis_config={"include_tip": False, "stroke_width": 2},
        ).shift(DOWN * 0.25)

        title = Text("Period: horizontal stretch of sine and cosine", font_size=30, color=BLUE).to_edge(UP)
        self.play(Write(title), run_time=0.5)
        self.wait(d[0] - 0.5)

        self.play(title.animate.scale(0.78).to_edge(UP), run_time=0.5)
        self.play(Create(ax), run_time=0.5)
        base = ax.plot(lambda x: np.sin(x), color=YELLOW, x_range=[0, 6.5], stroke_width=3)
        self.play(Create(base), run_time=0.5)
        p0 = MathTex(r"T=2\pi", font_size=30, color=YELLOW).next_to(ax, UP, buff=0.1).shift(LEFT * 2.2)
        self.play(FadeIn(p0), run_time=0.5)
        self.wait(d[1] - 1.5)

        self.play(FadeOut(p0), run_time=0.5)
        ktxt = MathTex(r"y=\sin(kx)", font_size=32).to_edge(DOWN)
        self.play(FadeIn(ktxt), run_time=0.5)
        self.wait(d[2] - 0.5)

        self.play(FadeOut(ktxt), run_time=0.5)
        g2 = ax.plot(lambda x: np.sin(2 * x), color=GREEN, x_range=[0, 6.5], stroke_width=3)
        self.play(Create(g2), run_time=0.5)
        p2 = MathTex(r"k>1\Rightarrow T=\frac{2\pi}{k}", font_size=28, color=GREEN).next_to(ax, UP, buff=0.08).shift(RIGHT * 0.5)
        self.play(FadeIn(p2), run_time=0.5)
        self.wait(d[3] - 1.0)

        self.play(FadeOut(p2), run_time=0.5)
        gh = ax.plot(lambda x: np.sin(0.5 * x), color=RED, x_range=[0, 6.5], stroke_width=3)
        self.play(Create(gh), run_time=0.5)
        ph = MathTex(r"0<k<1\Rightarrow T>2\pi", font_size=28, color=RED).next_to(ax, UP, buff=0.08).shift(LEFT * 1.0)
        self.play(FadeIn(ph), run_time=0.5)
        self.wait(d[4] - 1.0)

        self.play(FadeOut(ph), run_time=0.5)
        cosn = VGroup(MathTex(r"\cos(kx)", font_size=28), Text("same period rule", font_size=24)).arrange(RIGHT, buff=0.15).to_edge(DOWN)
        self.play(FadeIn(cosn), run_time=0.5)
        self.wait(d[5] - 0.5)

        self.play(FadeOut(cosn), run_time=0.5)
        br = SurroundingRectangle(VGroup(base, g2, gh), buff=0.18, color=WHITE, stroke_width=2)
        self.play(Create(br), run_time=0.5)
        self.wait(d[6] - 0.5)

        self.play(FadeOut(br), run_time=0.5)
        eng = Text("Period is visible spacing between matching peaks", font_size=26).to_edge(DOWN)
        self.play(FadeIn(eng), run_time=0.5)
        self.wait(d[7] - 0.5)

        self.play(FadeOut(eng), run_time=0.5)
        inv = Text("Horizontal scale changes period; vertical scale changes amplitude", font_size=24).to_edge(DOWN)
        self.play(FadeIn(inv), run_time=0.5)
        self.wait(d[8] - 0.5)

        self.play(FadeOut(inv), run_time=0.5)
        fin = Text("Compressing x speeds repetition; stretching x slows it", font_size=26, color=GOLD).to_edge(DOWN)
        self.play(FadeIn(fin), run_time=0.5)
        self.wait(d[9] - 2.0)

        self.play(FadeOut(title), FadeOut(ax), FadeOut(base), FadeOut(g2), FadeOut(gh), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
