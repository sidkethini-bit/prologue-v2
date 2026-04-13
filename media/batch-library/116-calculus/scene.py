from manim import *


class LhopitalRule116Scene(Scene):
    D = [6.29, 6.87, 8.02, 7.27, 6.43, 7.68, 7.42, 6.10, 7.71, 6.60]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[-1.5, 1.5, 0.5],
            y_range=[-1.2, 1.2, 0.5],
            x_length=9,
            y_length=3.8,
            axis_config={"include_numbers": True, "font_size": 24},
        ).shift(DOWN * 0.35)

        f_plot = axes.plot(lambda x: np.sin(x), color=BLUE, x_range=[-1.3, 1.3])
        g_plot = axes.plot(lambda x: x, color=RED, x_range=[-1.3, 1.3])
        lf = MathTex(r"f(x)=\sin x", font_size=32, color=BLUE).to_corner(UL)
        lg = MathTex(r"g(x)=x", font_size=32, color=RED).next_to(lf, DOWN, aligned_edge=LEFT)

        x0 = 0.4
        p_f = Dot(axes.c2p(x0, np.sin(x0)), color=BLUE)
        p_g = Dot(axes.c2p(x0, x0), color=RED)
        tan_f = axes.plot(
            lambda x: np.sin(x0) + np.cos(x0) * (x - x0),
            color=BLUE,
            x_range=[-0.3, 1.0],
        )
        tan_g = axes.plot(lambda x: x0 + 1 * (x - x0), color=RED, x_range=[-0.3, 1.0])

        title = Text("L'Hopital: zero over zero", font_size=40, weight=BOLD).to_edge(UP)
        lim0 = MathTex(r"\displaystyle\lim_{x\to 0}\frac{\sin x}{x}", font_size=34).to_edge(DOWN)
        lim1 = MathTex(
            r"=\lim_{x\to 0}\frac{\cos x}{1}",
            font_size=34,
            color=YELLOW,
        ).next_to(lim0, DOWN, aligned_edge=LEFT)

        self.play(Write(title), run_time=0.5)
        self.play(FadeIn(lim0), run_time=0.5)
        self.wait(max(0, d[0] - 1.0))

        self.play(Create(axes), run_time=0.5)
        self.play(Create(f_plot), Write(lf), run_time=0.5)
        self.play(Create(g_plot), Write(lg), run_time=0.5)
        self.wait(max(0, d[1] - 1.5))

        znote = Text("Both → 0 at x = 0", font_size=28).next_to(axes, UP, buff=0.15)
        self.play(Write(znote), run_time=0.5)
        self.play(Indicate(VGroup(f_plot, g_plot), scale_factor=1.03), run_time=0.5)
        self.wait(max(0, d[2] - 1.0))

        self.play(FadeOut(znote), run_time=0.5)
        ratio = MathTex(r"\frac{f}{g}\ \text{ indeterminate}", font_size=30).next_to(axes, UP, buff=0.15)
        self.play(Write(ratio), run_time=0.5)
        self.wait(max(0, d[3] - 1.0))

        self.play(FadeOut(ratio), run_time=0.5)
        slope_txt = Text("Compare tangent slopes", font_size=28).next_to(axes, UP, buff=0.15)
        self.play(Write(slope_txt), run_time=0.5)
        self.play(FadeIn(p_f, p_g), run_time=0.5)
        self.wait(max(0, d[4] - 1.5))

        self.play(Create(tan_f), Create(tan_g), run_time=0.5)
        self.play(Indicate(tan_f, scale_factor=1.02), Indicate(tan_g, scale_factor=1.02), run_time=0.5)
        self.wait(max(0, d[5] - 1.0))

        self.play(FadeIn(lim1), run_time=0.5)
        slope2 = Text("Limit of f-prime over g-prime", font_size=28).next_to(axes, UP, buff=0.15)
        self.play(ReplacementTransform(slope_txt, slope2), run_time=0.5)
        self.wait(max(0, d[6] - 1.0))

        self.play(Indicate(p_f, scale_factor=1.3), Indicate(lim1, scale_factor=1.05), run_time=0.5)
        self.play(Indicate(tan_f, scale_factor=1.02), run_time=0.5)
        self.wait(max(0, d[7] - 1.0))

        geo = Text("Slopes capture first-order growth", font_size=26).to_edge(DOWN, buff=0.9)
        self.play(Write(geo), run_time=0.5)
        self.wait(max(0, d[8] - 0.5))

        fin = Text("Derivative ratio replaces height ratio", font_size=28, color=GREEN).move_to(geo)
        self.play(ReplacementTransform(geo, fin), run_time=0.5)
        self.wait(max(0, d[9] - 2.0))
        self.play(
            FadeOut(VGroup(title, lim0, lim1, axes, f_plot, g_plot, lf, lg, p_f, p_g, tan_f, tan_g, slope2, fin)),
            run_time=0.5,
        )
        self.wait(0.5)
