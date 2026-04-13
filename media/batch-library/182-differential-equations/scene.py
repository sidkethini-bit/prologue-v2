from manim import *
import numpy as np

class SystemVectorFieldScene(Scene):
    D = [10.27, 9.75, 8.69, 9.43, 10.25, 9.58, 8.43, 8.07, 9.46, 7.06]
    def construct(self):
        d = self.D
        title = Text("Planar system as vector field", font_size=34, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        self.wait(d[0] - 0.55)

        sys = MathTex(r"x' = -y,\quad y' = x", font_size=32).next_to(title, DOWN, buff=0.18)
        self.play(Write(sys), run_time=0.55)
        self.wait(d[1] - 0.55)

        ax = Axes(
            x_range=[-2.4, 2.4, 1],
            y_range=[-2.2, 2.2, 1],
            x_length=6.8,
            y_length=5.0,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.3)
        xl = MathTex(r"x_1", font_size=26).next_to(ax.x_axis.get_end(), DOWN, buff=0.12)
        yl = MathTex(r"x_2", font_size=26).next_to(ax.y_axis.get_end(), LEFT, buff=0.1)

        vf = VGroup()
        for xi in np.linspace(-2.0, 2.0, 11):
            for yi in np.linspace(-1.8, 1.8, 9):
                vx, vy = -yi, xi
                n = np.sqrt(vx * vx + vy * vy) + 1e-6
                sc = 0.14 / n
                p0 = ax.c2p(xi - vx * sc / 2, yi - vy * sc / 2)
                p1 = ax.c2p(xi + vx * sc / 2, yi + vy * sc / 2)
                vf.add(Arrow(p0, p1, buff=0, stroke_width=1.3, max_tip_length_to_length_ratio=0.22, color=GRAY_B))

        tr = ParametricFunction(
            lambda t: ax.c2p(1.6 * np.cos(t), 1.6 * np.sin(t)),
            t_range=[0, TAU * 0.95],
            color=YELLOW,
            stroke_width=3.2,
        )

        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.6)
        self.play(Create(vf), run_time=0.95)
        self.wait(d[2] - 0.6 - 0.95)

        self.play(Create(tr), run_time=0.85)
        self.wait(d[3] - 0.85)

        eq = Text("Equilibria where both rates vanish", font_size=24).to_edge(DOWN)
        self.play(FadeIn(eq), run_time=0.55)
        self.wait(d[4] - 0.55)

        self.play(FadeOut(eq), run_time=0.5)
        jac = Text("Jacobian near fixed points predicts local geometry", font_size=22).shift(DOWN * 2.4)
        self.play(FadeIn(jac), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(jac), run_time=0.5)
        nul = Text("Nullclines split regions of consistent flow", font_size=24).to_edge(DOWN)
        self.play(FadeIn(nul), run_time=0.55)
        self.wait(d[6] - 0.55)

        self.play(FadeOut(nul), run_time=0.5)
        app = Text("Coupled models in bio and circuits look like this", font_size=22).shift(UP * 2.05)
        self.play(FadeIn(app), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(app), run_time=0.5)
        self.play(Indicate(tr, scale_factor=1.02), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(FadeOut(title), FadeOut(sys), FadeOut(ax), FadeOut(xl), FadeOut(yl), FadeOut(vf), FadeOut(tr), run_time=0.55)
        fin = Text("Trajectories follow the coupled vector field", font_size=28).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
