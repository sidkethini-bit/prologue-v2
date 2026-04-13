from manim import *


class SeriesStackScene(Scene):
    D = [7.71, 7.27, 7.25, 7.92, 7.85, 7.42, 8.14, 9.07, 7.20, 8.69]

    def construct(self):
        d = self.D
        title = Text("Arithmetic vs geometric partial sums", font_size=32, color=BLUE)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(FadeOut(title), run_time=0.5)
        ar_lab = Text("Arithmetic", font_size=30, color=YELLOW).shift(LEFT * 3.3 + UP * 2.0)
        self.play(FadeIn(ar_lab), run_time=0.65)
        w = 0.5
        base = LEFT * 3.3 + DOWN * 1.15
        bars_a = VGroup()
        y = 0.0
        for k in [1, 2, 3, 4]:
            h = 0.38 * k
            r = Rectangle(width=w, height=h, color=BLUE, fill_opacity=0.5, stroke_width=2)
            r.move_to(base + UP * (y + h / 2))
            y += h + 0.07
            bars_a.add(r)
        self.play(LaggedStart(*[GrowFromCenter(b) for b in bars_a], lag_ratio=0.2), run_time=1.25)
        self.wait(d[1] - 1.9)

        ar_form = MathTex(r"S_n=n\frac{a_1+a_n}{2}", font_size=28).shift(LEFT * 3.3 + DOWN * 2.45)
        self.play(Write(ar_form), run_time=1.0)
        self.wait(d[2] - 1.0)

        self.play(Indicate(VGroup(bars_a, ar_form), scale_factor=1.02), run_time=0.75)
        self.wait(d[3] - 0.75)

        geo_lab = Text("Geometric", font_size=30, color=GREEN).shift(RIGHT * 3.1 + UP * 2.0)
        self.play(FadeIn(geo_lab), run_time=0.65)
        ratios = [1.0, 0.62, 0.38, 0.24]
        bars_g = VGroup()
        base_g = RIGHT * 3.1 + DOWN * 1.15
        yg = 0.0
        for ri in ratios:
            h = 0.35 + ri * 1.1
            r = Rectangle(width=w * 1.05, height=h, color=TEAL, fill_opacity=0.5, stroke_width=2)
            r.move_to(base_g + UP * (yg + h / 2))
            yg += h + 0.06
            bars_g.add(r)
        self.play(LaggedStart(*[GrowFromCenter(b) for b in bars_g], lag_ratio=0.2), run_time=1.25)
        self.wait(d[4] - 1.9)

        geo_form = MathTex(r"S_n=a_1\frac{1-r^n}{1-r}", font_size=26).shift(RIGHT * 3.1 + DOWN * 2.45)
        self.play(Write(geo_form), run_time=1.0)
        self.wait(d[5] - 1.0)

        self.play(Indicate(bars_g, scale_factor=1.02), run_time=0.75)
        self.wait(d[6] - 0.75)

        inf = MathTex(r"|r|<1 \Rightarrow S_\infty=\frac{a}{1-r}", font_size=26).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(inf), run_time=1.0)
        self.wait(d[7] - 1.0)

        self.play(FadeOut(inf), run_time=0.5)
        cmp = Text("Linear steps vs scaled layers", font_size=28).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(cmp), run_time=0.75)
        self.wait(d[8] - 1.25)

        self.play(FadeOut(cmp), run_time=0.5)
        bridge = Text("Partial sums preview the total", font_size=28).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(bridge), run_time=0.75)
        self.wait(d[9] - 1.25)

        self.play(
            FadeOut(bridge),
            FadeOut(geo_form),
            FadeOut(bars_g),
            FadeOut(geo_lab),
            FadeOut(ar_form),
            FadeOut(bars_a),
            FadeOut(ar_lab),
            run_time=0.5,
        )
        self.wait(0.5)
