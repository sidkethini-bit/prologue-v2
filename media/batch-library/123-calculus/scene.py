from manim import *


class SeriesComparison123Scene(Scene):
    D = [6.67, 7.80, 7.03, 6.55, 6.89, 7.03, 6.72, 6.67, 7.15, 5.95]

    def construct(self):
        d = self.D
        title = Text("Comparison tests for series", font_size=38, weight=BOLD).to_edge(UP)

        axes = Axes(
            x_range=[0, 8, 1],
            y_range=[0, 1.2, 0.25],
            x_length=9,
            y_length=3.5,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.2)

        n_vals = np.arange(1, 8, dtype=float)
        conv_h = 1.0 / (n_vals ** 2)
        div_h = 1.0 / n_vals

        bars_a = VGroup()
        bars_b = VGroup()
        for i, n in enumerate(n_vals):
            ha = conv_h[i]
            hb = min(div_h[i], 1.05)
            p0 = axes.c2p(n, 0)
            p1a = axes.c2p(n, ha)
            p1b = axes.c2p(n, hb)
            h_a = max(0.08, p1a[1] - p0[1])
            h_b = max(0.08, p1b[1] - p0[1])
            ra = Rectangle(
                width=0.45,
                height=h_a,
                fill_color=BLUE,
                fill_opacity=0.6,
                stroke_width=1,
            )
            ra.move_to((p0 + p1a) / 2)
            rb = Rectangle(
                width=0.45,
                height=h_b,
                fill_color=RED,
                fill_opacity=0.45,
                stroke_width=1,
            )
            rb.move_to((p0 + p1b) / 2)
            bars_a.add(ra)
            bars_b.add(rb)

        leg1 = Text("1/n² benchmark", font_size=24, color=BLUE).to_corner(UL).shift(DOWN * 0.9 + RIGHT * 0.2)
        leg2 = Text("1/n benchmark", font_size=24, color=RED).next_to(leg1, DOWN, aligned_edge=LEFT)

        note = MathTex(r"0 \le a_n \le b_n", font_size=30).to_edge(DOWN, buff=0.5)
        limc = MathTex(r"\lim \frac{a_n}{b_n}=L>0", font_size=30, color=YELLOW).next_to(note, UP, buff=0.15)

        self.play(Write(title), run_time=0.5)
        self.play(Create(axes), run_time=0.5)
        self.wait(max(0, d[0] - 1.0))

        self.play(FadeIn(bars_a), Write(leg1), run_time=0.5)
        self.play(Indicate(bars_a, scale_factor=1.02), run_time=0.5)
        self.wait(max(0, d[1] - 1.0))

        self.play(FadeIn(bars_b), Write(leg2), run_time=0.5)
        self.wait(max(0, d[2] - 1.0))

        self.play(bars_a.animate.shift(UP * 0.05).shift(DOWN * 0.05), run_time=0.5)
        self.play(Indicate(bars_b[2], scale_factor=1.05), run_time=0.5)
        self.wait(max(0, d[3] - 1.0))

        self.play(Write(note), run_time=0.5)
        self.wait(max(0, d[4] - 0.5))

        self.play(Write(limc), run_time=0.5)
        self.play(Indicate(limc, scale_factor=1.05), run_time=0.5)
        self.wait(max(0, d[5] - 1.0))

        ptxt = Text("p-series: p>1 converges", font_size=26, color=BLUE).next_to(title, DOWN, buff=0.12)
        self.play(Write(ptxt), run_time=0.5)
        self.wait(max(0, d[6] - 0.5))

        self.play(FadeOut(ptxt), run_time=0.5)
        htxt = Text("Harmonic tail diverges", font_size=26, color=RED).next_to(title, DOWN, buff=0.12)
        self.play(Write(htxt), run_time=0.5)
        self.wait(max(0, d[7] - 0.5))

        self.play(FadeOut(htxt), run_time=0.5)
        ev = Text("Inequalities only need eventual control", font_size=26, color=GREEN).next_to(title, DOWN, buff=0.12)
        self.play(Write(ev), run_time=0.5)
        self.wait(max(0, d[8] - 0.5))

        self.wait(max(0, d[9] - 2.0))
        self.play(
            FadeOut(VGroup(title, axes, bars_a, bars_b, leg1, leg2, note, limc, ev)),
            run_time=0.5,
        )
        self.wait(0.5)
