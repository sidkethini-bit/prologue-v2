from manim import *
import numpy as np


class SVD284Scene(Scene):
    D = [6.1, 5.09, 4.08, 4.61, 5.19, 5.16, 4.49, 4.75, 5.47, 4.97]

    def construct(self):
        d = self.D
        t0 = Text("Singular value decomposition", font_size=36, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.55).to_edge(UP), run_time=0.55)
        fac = MathTex(r"A = U \Sigma V^{\mathsf{T}}", font_size=40)
        fac.next_to(t0, DOWN, buff=0.45)
        self.play(Write(fac), run_time=0.7)
        self.wait(d[1] - 0.55 - 0.7)

        self.play(FadeOut(fac), run_time=0.5)
        c0 = Text("Start with the unit circle", font_size=30).next_to(t0, DOWN, buff=0.4)
        self.play(FadeIn(c0), run_time=0.55)
        self.wait(d[2] - 0.5 - 0.55)

        self.play(FadeOut(c0), run_time=0.5)
        circle = ParametricFunction(
            lambda t: np.array([1.3 * np.cos(t), 1.3 * np.sin(t), 0]),
            t_range=[0, TAU],
            color=YELLOW,
        ).shift(DOWN * 0.2)
        self.play(Create(circle), run_time=0.85)
        self.wait(d[3] - 0.5 - 0.85)

        self.play(
            circle.animate.apply_matrix([[1.35, 0.25], [0.15, 0.75]]),
            run_time=0.95,
        )
        self.wait(d[4] - 0.95)

        self.play(
            circle.animate.apply_matrix([[0.92, -0.38], [0.38, 0.92]]),
            run_time=0.95,
        )
        self.wait(d[5] - 0.95)

        self.play(Indicate(circle, scale_factor=1.02), run_time=0.55)
        self.wait(d[6] - 0.55)

        sig = Text("Semi-axes: singular values", font_size=28, color=ORANGE).to_edge(DOWN)
        self.play(FadeIn(sig), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(sig), run_time=0.5)
        comp = Text("Orthogonal, stretch, orthogonal", font_size=28)
        comp.to_edge(DOWN)
        self.play(FadeIn(comp), run_time=0.55)
        self.wait(d[8] - 0.5 - 0.55)

        self.play(FadeOut(comp), FadeOut(circle), run_time=0.5)
        fin = Text("A circle becomes an ellipse", font_size=32, color=GOLD)
        self.play(Write(fin), run_time=0.6)
        self.wait(d[9] - 0.5 - 0.6)

        self.play(FadeOut(fin), FadeOut(t0), run_time=0.5)
        self.wait(0.5)
