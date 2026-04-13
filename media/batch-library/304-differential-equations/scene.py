from manim import *
import numpy as np

class LotkaVolterraScene(Scene):
    D = [9.12, 8.55, 9.34, 8.67, 9.07, 9.87, 10.01, 8.71, 8.26, 6.26]
    def construct(self):
        d = self.D
        title = Text("Lotka–Volterra phase plane", font_size=34, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        self.wait(d[0] - 0.55)

        eqs = MathTex(r"x' = \alpha x - \beta xy,\quad y' = \delta xy - \gamma y", font_size=22).next_to(title, DOWN, buff=0.15)
        self.play(Write(eqs), run_time=0.6)
        self.wait(d[1] - 0.6)

        ax = Axes(
            x_range=[0, 3.2, 0.5],
            y_range=[0, 3.2, 0.5],
            x_length=6.2,
            y_length=5.0,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.25)
        xl = MathTex(r"\text{prey}", font_size=22).next_to(ax.x_axis.get_end(), DOWN, buff=0.12)
        yl = MathTex(r"\text{pred}", font_size=22).next_to(ax.y_axis.get_end(), LEFT, buff=0.1)

        def orbit(t):
            u = 1.55 + 0.95 * np.cos(t) + 0.12 * np.cos(2 * t)
            v = 1.45 + 0.75 * np.sin(t) + 0.1 * np.sin(2 * t)
            return ax.c2p(u, v)

        loop = ParametricFunction(orbit, t_range=[0, TAU], color=YELLOW, stroke_width=3.0)
        eqpt = Dot(ax.c2p(1.55, 1.45), color=RED, radius=0.08)

        self.play(FadeOut(eqs), run_time=0.5)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.65)
        self.play(Create(loop), FadeIn(eqpt), run_time=0.9)
        self.wait(d[2] - 0.5 - 0.65 - 0.9)

        nul = Text("Nullclines cross at coexistence equilibrium", font_size=24).to_edge(DOWN)
        self.play(FadeIn(nul), run_time=0.55)
        self.wait(d[3] - 0.55)

        self.play(FadeOut(nul), run_time=0.5)
        ph = Text("Populations oscillate out of phase in time", font_size=24).shift(DOWN * 2.35)
        self.play(FadeIn(ph), run_time=0.55)
        self.wait(d[4] - 0.55)

        self.play(FadeOut(ph), run_time=0.5)
        neu = Text("Classic model is neutral: many nested cycles", font_size=22).to_edge(DOWN)
        self.play(FadeIn(neu), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(neu), run_time=0.5)
        extn = Text("Extensions add saturation for stability", font_size=24).shift(UP * 2.05)
        self.play(FadeIn(extn), run_time=0.55)
        self.wait(d[6] - 0.55)

        self.play(FadeOut(extn), run_time=0.5)
        cyc = Text("Closed orbit = endless predator–prey chase", font_size=24).to_edge(DOWN)
        self.play(FadeIn(cyc), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(cyc), run_time=0.5)
        self.play(Indicate(loop, scale_factor=1.02), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(FadeOut(title), FadeOut(ax), FadeOut(xl), FadeOut(yl), FadeOut(loop), FadeOut(eqpt), run_time=0.55)
        fin = Text("Phase portrait reveals cycles hidden in noisy time plots", font_size=26).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
