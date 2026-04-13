from manim import *


class InverseTrigReflect100Scene(Scene):
    D = [7.63, 7.61, 6.60, 7.39, 7.56, 6.96, 8.35, 6.29, 6.46, 8.23]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[-1.6, 1.6, 0.5],
            y_range=[-1.6, 1.6, 0.5],
            x_length=5.5,
            y_length=5.5,
            axis_config={"include_numbers": False, "font_size": 24},
        ).shift(LEFT * 0.35)
        diag = DashedLine(axes.c2p(-1.4, -1.4), axes.c2p(1.4, 1.4), color=GRAY, stroke_width=2)
        yx = MathTex(r"y=x", font_size=32, color=GRAY).next_to(axes.c2p(1.0, 1.15), UR, buff=0.1)

        t0 = Text("Inverse trig as reflection", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.5).to_edge(UP), run_time=0.5)
        self.play(Create(axes), Create(diag), Write(yx), run_time=0.65)
        self.wait(d[1] - 0.5 - 0.65)

        sin_graph = axes.plot(lambda x: np.sin(x * PI), x_range=[-0.5, 0.5], color=BLUE, stroke_width=3)
        sin_lbl = MathTex(r"y=\sin x", font_size=30, color=BLUE).next_to(axes.c2p(0.35, 0.85), UP)
        self.play(Create(sin_graph), Write(sin_lbl), run_time=0.65)
        self.wait(d[2] - 0.65)

        invsin = axes.plot(lambda x: np.arcsin(x) / PI, x_range=[-0.95, 0.95], color=TEAL, stroke_width=3)
        ilbl = MathTex(r"y=\arcsin x", font_size=28, color=TEAL).next_to(axes.c2p(-0.7, -0.35), LEFT)
        self.play(Create(invsin), Write(ilbl), run_time=0.65)
        self.wait(d[3] - 0.65)

        self.play(FadeOut(sin_graph, sin_lbl, invsin, ilbl), run_time=0.5)
        cos_g = axes.plot(lambda x: np.cos(x * PI), x_range=[0.0, 1.0], color=ORANGE, stroke_width=3)
        cl = MathTex(r"y=\cos x", font_size=30, color=ORANGE).next_to(axes.c2p(0.5, -0.2), DOWN)
        self.play(Create(cos_g), Write(cl), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.65)

        self.play(FadeOut(cos_g, cl), run_time=0.5)
        tan_g = axes.plot(lambda x: np.tan(x * PI), x_range=[-0.42, 0.42], use_smoothing=False, color=RED, stroke_width=3)
        tl = MathTex(r"y=\tan x", font_size=30, color=RED).next_to(axes.c2p(0.25, 0.5), RIGHT)
        self.play(Create(tan_g), Write(tl), run_time=0.65)
        self.wait(d[5] - 0.5 - 0.65)

        atan_g = axes.plot(lambda x: np.arctan(x * 2.2) / (PI / 2), x_range=[-1.2, 1.2], color=MAROON, stroke_width=3)
        al = MathTex(r"y=\arctan x", font_size=28, color=MAROON).next_to(axes.c2p(1.0, 0.55), UP)
        self.play(Create(atan_g), Write(al), run_time=0.65)
        self.wait(d[6] - 0.65)

        self.play(Indicate(diag, scale_factor=1.02), run_time=0.65)
        self.wait(d[7] - 0.65)

        br = Text("Domain and range swap roles", font_size=28).to_edge(DOWN)
        self.play(FadeIn(br), run_time=0.65)
        self.wait(d[8] - 0.65)

        fin = Text("Reflection across y = x links each trig function to its inverse", font_size=28, color=GREEN).move_to(ORIGIN)
        self.play(
            FadeOut(t0, axes, diag, yx, tan_g, tl, atan_g, al, br),
            FadeIn(fin),
            run_time=0.65,
        )
        self.wait(d[9] - 0.65 - 1.0)
        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
