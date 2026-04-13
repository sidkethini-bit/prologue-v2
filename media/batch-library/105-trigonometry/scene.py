from manim import *


class PeriodicDataFit105Scene(Scene):
    D = [7.39, 6.99, 6.19, 6.58, 6.94, 6.55, 7.51, 7.71, 7.71, 7.06]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[0, 12, 2],
            y_range=[-2, 4, 1],
            x_length=10,
            y_length=3.8,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.35)
        xs = np.linspace(0.5, 11.5, 14)
        ys = 1.2 + 1.1 * np.sin(2 * PI * xs / 6.0) + 0.25 * np.random.RandomState(3).randn(len(xs))
        pts = VGroup(*[Dot(axes.c2p(x, y), radius=0.06, color=YELLOW) for x, y in zip(xs, ys)])
        wave = axes.plot(lambda t: 1.2 + 1.1 * np.sin(2 * PI * t / 6.0), x_range=[0, 12], color=BLUE, stroke_width=3)

        t0 = Text("Fitting periodic real-world data", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.52).to_edge(UP), Create(axes), run_time=0.65)
        self.wait(d[1] - 0.5 - 0.65)

        self.play(FadeIn(pts), run_time=0.65)
        self.wait(d[2] - 0.65)

        lbl_d = MathTex(r"D", font_size=32, color=BLUE).next_to(axes.c2p(6, 2.9), UP)
        self.play(Write(lbl_d), run_time=0.65)
        self.wait(d[3] - 0.65)

        lbl_T = MathTex(r"T", font_size=32).next_to(axes.c2p(6, -1.5), DOWN)
        self.play(Write(lbl_T), run_time=0.65)
        self.wait(d[4] - 0.65)

        lbl_phi = MathTex(r"\phi", font_size=32).next_to(axes.c2p(1.5, 1.2), UL)
        self.play(Write(lbl_phi), run_time=0.65)
        self.wait(d[5] - 0.65)

        self.play(Create(wave), run_time=0.65)
        self.wait(d[6] - 0.65)

        self.play(Indicate(wave, scale_factor=1.02), run_time=0.65)
        self.wait(d[7] - 0.65)

        note = Text("Tides, temperature: same sinusoid story, different periods", font_size=26).to_edge(DOWN)
        self.play(FadeIn(note), run_time=0.65)
        self.wait(d[8] - 0.65)

        fin = MathTex(r"y = D + A\sin\Big(\tfrac{2\pi}{T}t+\phi\Big)", font_size=32, color=GREEN).move_to(ORIGIN + UP * 0.5)
        self.play(
            FadeOut(t0, axes, pts, wave, lbl_d, lbl_T, lbl_phi, note),
            FadeIn(fin),
            run_time=0.65,
        )
        self.wait(d[9] - 0.65 - 1.0)
        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
