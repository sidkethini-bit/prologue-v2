from manim import *


class DeMoivre216Scene(Scene):
    D = [9.70, 9.12, 8.81, 8.04, 8.71, 7.95, 7.99, 8.93, 8.35, 8.69]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[-2.2, 2.2, 1],
            y_range=[-2.2, 2.2, 1],
            x_length=5.2,
            y_length=5.2,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.2)

        title = Text("De Moivre: powers of z", font_size=36, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.58).to_edge(UP), run_time=0.65)
        dm = MathTex(
            r"(\cos\theta+i\sin\theta)^n=\cos n\theta+i\sin n\theta",
            font_size=26,
        ).shift(UP * 0.95)
        self.play(Write(dm), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65)

        self.play(FadeOut(dm), Create(axes), run_time=0.65)
        pol = MathTex(r"z=r(\cos\theta+i\sin\theta)", font_size=30).shift(UP * 1.05)
        self.play(Write(pol), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.65 - 0.65)

        self.play(FadeOut(pol), run_time=0.5)
        zn = MathTex(r"z^n=r^n(\cos n\theta+i\sin n\theta)", font_size=28).shift(UP * 1.05)
        self.play(Write(zn), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.5)

        self.play(FadeOut(zn), run_time=0.5)
        r, th = 0.9, PI / 6
        pts = [axes.c2p((r ** k) * np.cos(k * th), (r ** k) * np.sin(k * th)) for k in range(1, 6)]
        dots = VGroup(*[Dot(p, color=BLUE, radius=0.08) for p in pts])
        spr = Text("|z|<1: spiral inward", font_size=26).shift(UP * 1.05)
        self.play(FadeIn(spr), run_time=0.65)
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.2), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(spr), FadeOut(dots), run_time=0.5)
        r2, th2 = 1.12, PI / 7
        pts2 = [axes.c2p((r2 ** k) * np.cos(k * th2), (r2 ** k) * np.sin(k * th2)) for k in range(1, 6)]
        dots2 = VGroup(*[Dot(p, color=GREEN, radius=0.07) for p in pts2])
        spi = Text("Each power: +θ turn, ×r stretch", font_size=26).shift(UP * 1.05)
        self.play(FadeIn(spi), run_time=0.65)
        self.play(LaggedStart(*[FadeIn(d) for d in dots2], lag_ratio=0.15), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(spi), FadeOut(dots2), run_time=0.5)
        out = Text("|z|>1: spiral outward", font_size=28).shift(UP * 1.05)
        self.play(FadeIn(out), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(out), run_time=0.5)
        tri = Text("Links multiple-angle trig to algebra", font_size=28).shift(UP * 1.05)
        self.play(Write(tri), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(tri), run_time=0.5)
        root = MathTex(r"n\text{th roots: }\sqrt[n]{r},\ \theta/n + \frac{2\pi k}{n}", font_size=24).shift(UP * 1.0)
        self.play(Write(root), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(root), run_time=0.5)
        fin = Text("Watch z^k march: cycles, growth, or decay", font_size=26).shift(UP * 1.0)
        self.play(FadeIn(fin), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(FadeOut(fin), FadeOut(axes), FadeOut(title), run_time=0.5)
        self.wait(0.5)
