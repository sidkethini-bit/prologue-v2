from manim import *
import numpy as np

class CharacteristicRootsScene(Scene):
    D = [9.36, 9.77, 8.83, 8.79, 9.94, 9.12, 8.95, 7.73, 8.26, 7.99]
    def construct(self):
        d = self.D
        title = Text("Characteristic equation", font_size=38, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        self.wait(d[0] - 0.55)

        ch = MathTex(r"a r^2 + b r + c = 0", font_size=36).shift(UP * 0.95)
        self.play(Write(ch), run_time=0.55)
        self.wait(d[1] - 0.55)

        sub = MathTex(r"y = e^{rt} \Rightarrow \text{characteristic poly}", font_size=28).next_to(ch, DOWN, buff=0.35)
        self.play(Write(sub), run_time=0.55)
        self.wait(d[2] - 0.55)

        self.play(FadeOut(sub), run_time=0.5)
        ax = Axes(
            x_range=[0, 4.5, 1],
            y_range=[-1.2, 1.2, 0.5],
            x_length=7.0,
            y_length=2.6,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.85)
        od = ax.plot(lambda t: 0.85 * np.exp(-0.9 * t), x_range=[0, 4.4], color=RED, stroke_width=2.8)
        cr = ax.plot(lambda t: (1.0 + 0.9 * t) * np.exp(-1.1 * t), x_range=[0, 4.4], color=ORANGE, stroke_width=2.8)
        ud = ax.plot(lambda t: 0.9 * np.exp(-0.35 * t) * np.cos(2.2 * t), x_range=[0, 4.4], color=BLUE, stroke_width=2.8)

        self.play(Create(ax), run_time=0.55)
        self.play(Create(od), run_time=0.65)
        self.wait(d[3] - 0.55 - 0.65)

        lab1 = Text("Overdamped: two real roots", font_size=22, color=RED).to_edge(DOWN)
        self.play(FadeIn(lab1), run_time=0.55)
        self.wait(d[4] - 0.55)

        self.play(FadeOut(lab1), Create(cr), run_time=0.65)
        self.wait(d[5] - 0.65)

        lab2 = Text("Critically damped: repeated root", font_size=22, color=ORANGE).to_edge(DOWN)
        self.play(FadeIn(lab2), run_time=0.55)
        self.wait(d[6] - 0.55)

        self.play(FadeOut(lab2), Create(ud), run_time=0.65)
        self.wait(d[7] - 0.65)

        lab3 = Text("Underdamped: complex roots → decaying oscillation", font_size=22, color=BLUE).to_edge(DOWN)
        self.play(FadeIn(lab3), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(FadeOut(lab3), FadeOut(title), FadeOut(ch), FadeOut(ax), FadeOut(od), FadeOut(cr), FadeOut(ud), run_time=0.55)
        fin = Text("Discriminant b²−4ac switches the response shape", font_size=28).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
