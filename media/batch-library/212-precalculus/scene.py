from manim import *


class ParametricTrace212Scene(Scene):
    D = [8.57, 9.24, 9.91, 9.41, 7.63, 8.43, 9.91, 9.63, 7.56, 9.39]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[-1.6, 1.6, 1],
            y_range=[-1.6, 1.6, 1],
            x_length=4.8,
            y_length=4.8,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.25)

        title = Text("Parametric curves", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.58).to_edge(UP), run_time=0.65)
        knob = MathTex(r"P(t)=\bigl(x(t),\,y(t)\bigr)", font_size=34).shift(UP * 1.0)
        self.play(Write(knob), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65)

        self.play(FadeOut(knob), run_time=0.5)
        self.play(Create(axes), run_time=0.65)
        circ = ParametricFunction(
            lambda t: axes.c2p(np.cos(t), np.sin(t)),
            t_range=[0, TAU],
            color=BLUE,
            stroke_width=3,
        )
        lbl = MathTex(r"x=\cos t,\ y=\sin t", font_size=30).shift(UP * 1.05)
        self.play(Write(lbl), run_time=0.65)
        self.play(Create(circ), run_time=0.65)
        self.wait(d[2] - 0.5 - 0.65 - 0.65 - 0.65)

        self.play(FadeOut(lbl), FadeOut(circ), run_time=0.5)
        para = ParametricFunction(
            lambda t: axes.c2p(0.9 * t - 0.9, 0.35 * (0.9 * t - 0.9) ** 2 - 0.2),
            t_range=[-0.5, 2.2],
            color=GREEN,
            stroke_width=3,
        )
        lp = MathTex(r"x=t,\ y=t^2", font_size=32).shift(UP * 1.05)
        self.play(Write(lp), run_time=0.65)
        self.play(Create(para), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(lp), FadeOut(para), run_time=0.5)
        spd = Text("Same path, different t-speed: reparameterize", font_size=26).shift(UP * 0.95)
        self.play(FadeIn(spd), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.5)

        self.play(FadeOut(spd), run_time=0.5)
        plane = Text("x-y plot hides t but keeps the trace", font_size=28).shift(UP * 0.95)
        self.play(Write(plane), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.5)

        self.play(FadeOut(plane), run_time=0.5)
        phys = Text("Components = independent motions that combine", font_size=26).shift(UP * 0.95)
        self.play(FadeIn(phys), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(phys), run_time=0.5)
        elim = MathTex(r"\text{eliminate } t \Rightarrow x\text{–}y \text{ equation}", font_size=28).shift(UP * 0.95)
        self.play(Write(elim), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(elim), run_time=0.5)
        circ_b = ParametricFunction(
            lambda t: axes.c2p(np.cos(t), np.sin(t)),
            t_range=[0, TAU],
            color=BLUE,
            stroke_width=3,
        )
        dot = Dot(axes.c2p(1, 0), color=YELLOW)
        self.play(Create(circ_b), run_time=0.65)
        self.play(FadeIn(dot), run_time=0.5)
        self.play(Indicate(dot), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65 - 0.5 - 0.65)

        self.play(FadeOut(dot), FadeOut(circ_b), run_time=0.5)
        fin = Text("Parametric form: direction, timing, physics-friendly", font_size=26).shift(UP * 0.9)
        self.play(FadeIn(fin), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(FadeOut(fin), FadeOut(axes), FadeOut(title), run_time=0.5)
        self.wait(0.5)
