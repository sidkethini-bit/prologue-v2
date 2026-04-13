from manim import *


class SecCscCotAsymptotes106Scene(Scene):
    D = [8.16, 8.26, 7.37, 8.04, 6.75, 8.28, 8.62, 7.61, 8.16, 6.67]

    def construct(self):
        d = self.D
        ax1 = Axes(
            x_range=[-3.5, 3.5, 1],
            y_range=[-4, 4, 2],
            x_length=5.2,
            y_length=2.2,
            axis_config={"include_numbers": False, "font_size": 18},
        ).shift(UP * 1.35 + LEFT * 2.3)
        ax2 = ax1.copy().shift(RIGHT * 4.6)
        ax3 = ax1.copy().shift(DOWN * 2.55 + LEFT * 2.3 + RIGHT * 2.3)

        def vasy(ax, xs):
            return VGroup(*[DashedLine(ax.c2p(x, -4), ax.c2p(x, 4), color=RED, stroke_width=1.5) for x in xs])

        sec_g = ax1.plot(lambda x: 1 / np.cos(x), x_range=[-1.35, 1.35], use_smoothing=False, color=ORANGE, stroke_width=2)
        csc_g = ax2.plot(lambda x: 1 / np.sin(x), x_range=[-2.95, -0.2], use_smoothing=False, color=TEAL, stroke_width=2)
        csc_g2 = ax2.plot(lambda x: 1 / np.sin(x), x_range=[0.2, 2.95], use_smoothing=False, color=TEAL, stroke_width=2)
        cot_g = ax3.plot(lambda x: np.cos(x) / np.sin(x), x_range=[-2.9, -0.15], use_smoothing=False, color=PURPLE, stroke_width=2)
        cot_g2 = ax3.plot(lambda x: np.cos(x) / np.sin(x), x_range=[0.15, 2.9], use_smoothing=False, color=PURPLE, stroke_width=2)

        a1 = vasy(ax1, [-PI / 2, PI / 2])
        a2 = vasy(ax2, [-PI, 0, PI])
        a3 = vasy(ax3, [-PI, 0, PI])

        t0 = Text("Secant, cosecant, cotangent", font_size=36, weight=BOLD).to_edge(UP)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.48).to_edge(UP), Create(ax1), Create(a1), Create(sec_g), run_time=0.65)
        l1 = MathTex(r"y=\sec x", font_size=26, color=ORANGE).next_to(ax1, UP, buff=0.08)
        self.play(Write(l1), run_time=0.65)
        self.wait(d[1] - 0.65 * 2)

        self.play(Indicate(a1, scale_factor=1.02), run_time=0.65)
        self.wait(d[2] - 0.65)

        self.play(Create(ax2), Create(a2), Create(csc_g), Create(csc_g2), run_time=0.65)
        l2 = MathTex(r"y=\csc x", font_size=26, color=TEAL).next_to(ax2, UP, buff=0.08)
        self.play(Write(l2), run_time=0.65)
        self.wait(d[3] - 0.65 * 2)

        self.play(Indicate(csc_g, scale_factor=1.03), run_time=0.65)
        self.wait(d[4] - 0.65)

        self.play(Create(ax3), Create(a3), Create(cot_g), Create(cot_g2), run_time=0.65)
        l3 = MathTex(r"y=\cot x", font_size=26, color=PURPLE).next_to(ax3, UP, buff=0.08)
        self.play(Write(l3), run_time=0.65)
        self.wait(d[5] - 0.65 * 2)

        self.play(Indicate(cot_g, scale_factor=1.04), Indicate(cot_g2, scale_factor=1.04), run_time=0.65)
        self.wait(d[6] - 0.65 * 2)

        note = Text("Division by zero ⇒ vertical asymptotes", font_size=28).to_edge(DOWN)
        self.play(FadeIn(note), run_time=0.65)
        self.wait(d[7] - 0.65)

        self.play(Indicate(a2, scale_factor=1.02), Indicate(a3, scale_factor=1.02), run_time=0.65)
        self.wait(d[8] - 0.65)

        fin = Text("Mark asymptotes where cosine or sine hits zero", font_size=28, color=GREEN).move_to(ORIGIN)
        self.play(
            FadeOut(t0, ax1, ax2, ax3, a1, a2, a3, sec_g, csc_g, csc_g2, cot_g, cot_g2, l1, l2, l3, note),
            FadeIn(fin),
            run_time=0.65,
        )
        self.wait(d[9] - 0.65 - 1.0)
        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
