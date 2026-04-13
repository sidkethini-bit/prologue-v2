from manim import *
import numpy as np


class BoxPlotScene(Scene):
    D = [7.62, 6.88, 8.07, 7.03, 7.4, 8.07, 7.78, 6.88, 7.17, 8.07]

    def construct(self):
        d = self.D
        data = np.array([1.0, 2.1, 2.4, 3.0, 3.2, 3.5, 4.0, 4.8, 5.2, 6.5])
        q1, med, q3 = np.percentile(data, [25, 50, 75])
        lo, hi = float(data[0]), float(data[-1])
        nl = NumberLine(x_range=[0, 7, 1], length=10, include_numbers=True, font_size=22).shift(DOWN * 0.5)

        t0 = Text("Building a box plot from sorted data", font_size=38, color=BLUE).to_edge(UP, buff=0.3)
        self.play(Write(t0), run_time=0.9)
        self.wait(max(0.0, d[0] - 0.9))

        dots = VGroup(*[Dot(nl.n2p(float(v)), radius=0.07, color=TEAL) for v in data])
        self.play(Create(nl), FadeIn(dots), run_time=1.1)
        self.wait(max(0.0, d[1] - 1.1))

        self.play(FadeOut(dots), run_time=0.55)
        self.wait(max(0.0, d[2] - 0.55))

        wlo = nl.n2p(lo)
        whi = nl.n2p(hi)
        yb = -0.15
        whisk_lo = Line([wlo[0], yb, 0], [wlo[0], 0.15, 0], color=WHITE, stroke_width=3)
        whisk_hi = Line([whi[0], yb, 0], [whi[0], 0.15, 0], color=WHITE, stroke_width=3)
        cap_lo = Line([wlo[0] - 0.12, yb, 0], [wlo[0] + 0.12, yb, 0], color=WHITE, stroke_width=3)
        cap_hi = Line([whi[0] - 0.12, yb, 0], [whi[0] + 0.12, yb, 0], color=WHITE, stroke_width=3)
        self.play(Create(whisk_lo), Create(whisk_hi), Create(cap_lo), Create(cap_hi), run_time=0.95)
        self.wait(max(0.0, d[3] - 0.95))

        q1p, q3p = nl.n2p(q1), nl.n2p(q3)
        medp = nl.n2p(med)
        box = Rectangle(
            width=max(q3p[0] - q1p[0], 0.15), height=0.55,
            fill_color=BLUE, fill_opacity=0.35, stroke_width=2, stroke_color=WHITE,
        ).move_to([(q1p[0] + q3p[0]) / 2, yb, 0])
        self.play(FadeIn(box), run_time=0.65)
        self.wait(max(0.0, d[4] - 0.65))

        med_line = Line([medp[0], yb - 0.28, 0], [medp[0], yb + 0.28, 0], color=YELLOW, stroke_width=4)
        self.play(Create(med_line), run_time=0.55)
        self.wait(max(0.0, d[5] - 0.55))

        q3t = MathTex(r"Q_3", font_size=28, color=GREEN).next_to(box, UP, buff=0.2)
        self.play(FadeIn(q3t), run_time=0.55)
        self.wait(max(0.0, d[6] - 0.55))

        iqr = Text("Box width = IQR (middle 50%)", font_size=26, color=TEAL).to_edge(DOWN, buff=0.32)
        self.play(FadeIn(iqr), run_time=0.7)
        self.wait(max(0.0, d[7] - 0.7))
        self.play(FadeOut(iqr), FadeOut(q3t), run_time=0.5)

        out = Dot(nl.n2p(6.5), color=RED, radius=0.1)
        self.play(FadeIn(out), run_time=0.55)
        self.wait(max(0.0, d[8] - 0.5 - 0.55))

        fin = Text("Compare batches: center, spread, outliers", font_size=26, color=GOLD).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(fin), run_time=0.75)
        self.wait(max(0.0, d[9] - 0.75))

        grp = VGroup(nl, whisk_lo, whisk_hi, cap_lo, cap_hi, box, med_line, out)
        self.play(FadeOut(t0), FadeOut(grp), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
