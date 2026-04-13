from manim import *


class HistogramBinsScene(Scene):
    D = [9.84, 12.29, 12.07, 11.09, 9.55, 10.56, 9.55, 10.78, 9.46, 8.74]

    def construct(self):
        d = self.D
        base_y = -2.2
        bin_centers = [-2.0, 0.0, 2.0]
        bin_w = 1.35

        t0 = Text("Histograms: bins & bar heights", font_size=36, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(max(0.01, d[0] - 0.65))

        self.play(FadeOut(t0), run_time=0.5)
        raw = Text("Numerical data → group into intervals", font_size=28, color=YELLOW)
        self.play(FadeIn(raw), run_time=0.65)
        self.wait(max(0.01, d[1] - 0.65 - 0.5))

        self.play(FadeOut(raw), run_time=0.5)
        axis = NumberLine(
            x_range=[0, 3, 1],
            length=5.5,
            include_numbers=True,
            font_size=28,
            color=GRAY_A,
        ).shift(DOWN * 2.0)
        bl = Text("Bin ranges on a number line", font_size=26).to_edge(UP)
        self.play(Create(axis), FadeIn(bl), run_time=0.85)
        self.wait(max(0.01, d[2] - 0.85 - 0.5))

        self.play(FadeOut(bl), run_time=0.5)
        dots = VGroup()
        vals = [(0.45, RED), (0.75, RED), (1.2, GREEN), (1.55, GREEN), (2.35, BLUE)]
        for xv, c in vals:
            p = axis.n2p(xv)
            dots.add(Dot(p, color=c, radius=0.11))
        self.play(FadeIn(dots), run_time=0.65)
        self.wait(max(0.01, d[3] - 0.65 - 0.5))

        self.play(Indicate(dots, scale_factor=1.15), run_time=0.65)
        self.wait(max(0.01, d[4] - 0.65))

        self.play(FadeOut(dots), run_time=0.5)
        freqs = [2, 2, 1]
        cols = [RED, GREEN, BLUE]
        bars = VGroup()
        for xc, h, col in zip(bin_centers, freqs, cols):
            h_scale = 0.55 * h
            r = Rectangle(width=bin_w, height=max(0.35, h_scale), color=col, fill_opacity=0.85, stroke_width=2)
            r.move_to(np.array([xc, base_y + h_scale / 2, 0]))
            bars.add(r)
        self.play(GrowFromCenter(bars[0]), run_time=0.55)
        self.play(GrowFromCenter(bars[1]), run_time=0.55)
        self.play(GrowFromCenter(bars[2]), run_time=0.55)
        self.wait(max(0.01, d[5] - 0.5 - 0.55 * 3))

        br = SurroundingRectangle(bars[1], color=YELLOW, buff=0.1)
        self.play(Create(br), run_time=0.55)
        self.wait(max(0.01, d[6] - 0.55))

        self.play(FadeOut(br), run_time=0.5)
        bw = Text("Choose bin width: not too wide, not too narrow", font_size=24, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(bw), run_time=0.65)
        self.wait(max(0.01, d[7] - 0.65 - 0.5))

        self.play(FadeOut(bw), run_time=0.5)
        touch = Text("Bars touch — axis is continuous", font_size=28, color=GOLD)
        self.play(Write(touch), run_time=0.65)
        self.wait(max(0.01, d[8] - 0.65 - 0.5))

        self.play(FadeOut(touch), run_time=0.5)
        fin = Text("Sort → count → stack bars", font_size=32, color=PURPLE_A)
        self.play(FadeIn(fin), run_time=0.65)
        self.wait(max(0.01, d[9] - 0.65 - 0.5 - 0.55 - 0.5))

        self.play(
            FadeOut(fin),
            FadeOut(bars),
            FadeOut(axis),
            run_time=0.55,
        )
        self.wait(0.5)
