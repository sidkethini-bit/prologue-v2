from manim import *


class DoubleAngleSpin102Scene(Scene):
    D = [6.75, 7.87, 6.46, 7.54, 8.21, 8.26, 8.07, 7.20, 7.01, 6.89]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[-1.5, 1.5, 0.5],
            y_range=[-1.5, 1.5, 0.5],
            x_length=5,
            y_length=5,
            axis_config={"include_tip": True, "font_size": 22},
        ).shift(LEFT * 0.4 + DOWN * 0.15)
        circ = Circle(radius=2.0, color=GRAY_B, stroke_width=2).move_to(axes.c2p(0, 0))
        O = axes.c2p(0, 0)

        t0 = Text("Double angle from faster spin", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.5).to_edge(UP), Create(axes), Create(circ), run_time=0.65)
        self.wait(d[1] - 0.5 - 0.65)

        theta = ValueTracker(0.4)
        P1 = always_redraw(lambda: Dot(axes.c2p(np.cos(theta.get_value()), np.sin(theta.get_value())), color=BLUE, radius=0.08))
        r1 = always_redraw(
            lambda: Line(O, axes.c2p(np.cos(theta.get_value()), np.sin(theta.get_value())), color=BLUE, stroke_width=3)
        )
        P2 = always_redraw(lambda: Dot(axes.c2p(np.cos(2 * theta.get_value()), np.sin(2 * theta.get_value())), color=RED, radius=0.08))
        r2 = always_redraw(
            lambda: Line(O, axes.c2p(np.cos(2 * theta.get_value()), np.sin(2 * theta.get_value())), color=RED, stroke_width=3)
        )
        self.play(Create(r1), GrowFromCenter(P1), run_time=0.65)
        self.wait(d[2] - 0.65)

        self.play(Create(r2), GrowFromCenter(P2), run_time=0.65)
        self.wait(d[3] - 0.65)

        self.play(theta.animate.set_value(1.1), run_time=2.2, rate_func=linear)
        self.wait(d[4] - 2.2)

        f1 = MathTex(r"\sin(2t)=2\sin t\cos t", font_size=32).to_edge(DOWN)
        self.play(Write(f1), run_time=0.65)
        self.wait(d[5] - 0.65)

        f2 = MathTex(r"\cos(2t)=\cos^2 t-\sin^2 t", font_size=32).to_edge(DOWN)
        self.play(ReplacementTransform(f1, f2), run_time=0.65)
        self.wait(d[6] - 0.65)

        f3 = MathTex(r"=2\cos^2 t-1=1-2\sin^2 t", font_size=28).next_to(f2, DOWN, buff=0.2)
        self.play(FadeIn(f3), run_time=0.65)
        self.wait(d[7] - 0.65)

        self.play(theta.animate.set_value(0.2), run_time=1.5, rate_func=smooth)
        self.wait(d[8] - 1.5)

        fin = Text("Angle 2t doubles the rotation speed on the same circle", font_size=28, color=GREEN).move_to(ORIGIN + UP * 0.3)
        self.play(
            FadeOut(t0, axes, circ, r1, r2, P1, P2, f2, f3),
            FadeIn(fin),
            run_time=0.65,
        )
        self.wait(d[9] - 0.65 - 1.0)
        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
