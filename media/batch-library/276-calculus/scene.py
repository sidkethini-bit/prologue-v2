from manim import *


class IntegralTestSeriesScene(Scene):
    D = [7.08, 8.52, 7.80, 7.01, 8.43, 8.02, 8.91, 7.54, 7.71, 6.86]

    def construct(self):
        d = self.D
        title = Text("Integral test for series", font_size=42, color=GOLD)
        self.play(Write(title), run_time=0.6)
        self.wait(d[0] - 0.6)

        self.play(title.animate.scale(0.48).to_edge(UP), run_time=0.5)
        hyp = MathTex(r"a_n = f(n),\ f>0,\ \text{decreasing}", font_size=30).to_edge(DOWN)
        self.play(Write(hyp), run_time=0.75)
        self.wait(d[1] - 0.5 - 0.75)

        self.play(FadeOut(hyp), run_time=0.5)
        ax = Axes(
            x_range=[0.5, 6.5, 1],
            y_range=[0, 1.2, 0.25],
            x_length=6.0,
            y_length=3.2,
            axis_config={"include_tip": True},
        ).shift(UP * 0.1)
        fcurve = ax.plot(lambda x: 1.1 / (x ** 0.85), x_range=[0.85, 6.2], color=BLUE)
        self.play(Create(ax), Create(fcurve), run_time=0.85)
        self.wait(d[2] - 0.5 - 0.85)

        rects = VGroup()
        for n in range(1, 7):
            h = 1.1 / (n ** 0.85)
            bl = ax.c2p(n, 0)
            tr = ax.c2p(n + 1, h)
            center = (bl + tr) / 2
            rw = abs(tr[0] - bl[0]) * 0.92
            rh = abs(tr[1] - bl[1])
            r = Rectangle(
                width=rw,
                height=rh,
                fill_opacity=0.35,
                color=YELLOW,
                stroke_width=1,
            )
            r.move_to(center)
            rects.add(r)
        self.play(FadeIn(rects), run_time=0.75)
        self.wait(d[3] - 0.5 - 0.75)

        self.play(FadeOut(rects), run_time=0.5)
        cmp = Text("Rectangle areas ↔ partial sums; curve ↔ integral", font_size=24).to_edge(DOWN)
        self.play(FadeIn(cmp), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.65)

        self.play(FadeOut(cmp), run_time=0.5)
        conv = MathTex(r"\int_1^{\infty} f(x)\,dx < \infty \Rightarrow \sum a_n \text{ converges}", font_size=26).to_edge(DOWN)
        self.play(Write(conv), run_time=0.85)
        self.wait(d[5] - 0.5 - 0.85)

        self.play(FadeOut(conv), run_time=0.5)
        div = MathTex(r"\int_1^{\infty} f(x)\,dx = \infty \Rightarrow \sum a_n \text{ diverges}", font_size=26).to_edge(DOWN)
        self.play(Write(div), run_time=0.85)
        self.wait(d[6] - 0.5 - 0.85)

        self.play(FadeOut(div), run_time=0.5)
        pic = Text("Series samples the same function the integral measures", font_size=26).to_edge(DOWN)
        self.play(FadeIn(pic), run_time=0.65)
        self.wait(d[7] - 0.5 - 0.65)

        self.play(FadeOut(pic), run_time=0.5)
        mono = Text("Need decreasing f so rectangles bracket the area cleanly", font_size=24).to_edge(DOWN)
        self.play(FadeIn(mono), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(mono), run_time=0.5)
        heart = Text("Discrete sum vs continuous area under one graph", font_size=28, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(heart), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(FadeOut(title), FadeOut(ax), FadeOut(fcurve), FadeOut(heart), run_time=0.5)
        self.wait(0.5)
