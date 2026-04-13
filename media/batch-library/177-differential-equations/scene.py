from manim import *
import numpy as np

class SHMPhasePortraitScene(Scene):
    D = [9.77, 9.58, 9.82, 9.67, 9.51, 8.59, 9.15, 8.50, 9.51, 8.62]
    def construct(self):
        d = self.D
        title = Text("Simple harmonic oscillator phase plane", font_size=32, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        self.wait(d[0] - 0.55)

        sys = MathTex(r"x' = v,\quad v' = -\omega^2 x", font_size=32).next_to(title, DOWN, buff=0.2)
        self.play(Write(sys), run_time=0.6)
        self.wait(d[1] - 0.6)

        ax = Axes(
            x_range=[-2.6, 2.6, 1],
            y_range=[-2.4, 2.4, 1],
            x_length=6.5,
            y_length=5.0,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.35)
        xl = MathTex(r"x", font_size=28).next_to(ax.x_axis.get_end(), DOWN, buff=0.15)
        vl = MathTex(r"v", font_size=28).next_to(ax.y_axis.get_end(), LEFT, buff=0.12)

        om = 1.2
        e1 = ParametricFunction(
            lambda t: ax.c2p(1.8 * np.cos(om * t), -1.8 * np.sin(om * t)),
            t_range=[0, TAU],
            color=BLUE,
            stroke_width=3.0,
        )
        e2 = ParametricFunction(
            lambda t: ax.c2p(1.1 * np.cos(om * t + 0.4), -1.1 * np.sin(om * t + 0.4)),
            t_range=[0, TAU],
            color=GREEN,
            stroke_width=3.0,
        )

        self.play(Create(ax), FadeIn(xl), FadeIn(vl), run_time=0.65)
        self.play(Create(e1), run_time=0.85)
        self.wait(d[2] - 0.65 - 0.85)

        self.play(Create(e2), run_time=0.8)
        self.wait(d[3] - 0.8)

        en = Text("Ellipses = constant energy shells", font_size=26, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(en), run_time=0.55)
        self.wait(d[4] - 0.55)

        self.play(FadeOut(en), run_time=0.5)
        cen = Text("Center equilibrium: neutral stability", font_size=26).shift(DOWN * 2.45)
        self.play(FadeIn(cen), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(cen), run_time=0.5)
        self.play(Indicate(e1, scale_factor=1.02), run_time=0.55)
        self.wait(d[6] - 0.55)

        eig = Text("Pure imaginary eigenvalues → closed orbits", font_size=24).shift(UP * 2.05)
        self.play(FadeIn(eig), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(eig), run_time=0.5)
        damp = Text("Add damping later to spiral inward", font_size=24).to_edge(DOWN)
        self.play(FadeIn(damp), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(
            FadeOut(title),
            FadeOut(sys),
            FadeOut(ax),
            FadeOut(xl),
            FadeOut(vl),
            FadeOut(e1),
            FadeOut(e2),
            FadeOut(damp),
            run_time=0.55,
        )
        fin = Text("SHM lives on nested ellipses in (x, v)", font_size=28).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
