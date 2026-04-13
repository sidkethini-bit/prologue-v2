from manim import *


class SpinnerProbabilityScene(Scene):
    D = [10.51, 10.78, 9.41, 11.16, 9.63, 10.08, 10.73, 8.79, 8.83, 8.86]

    def construct(self):
        d = self.D
        R = 2.2

        def wedge(a0, a1, color, opacity=0.75):
            n = 16
            pts = [ORIGIN]
            for i in range(n + 1):
                t = a0 + (a1 - a0) * i / n
                pts.append(np.array([R * np.cos(t), R * np.sin(t), 0]))
            return Polygon(*pts, color=color, fill_opacity=opacity, stroke_width=2)

        t0 = Text("Spinner = circle of chances", font_size=36, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(max(0.01, d[0] - 0.65))

        self.play(FadeOut(t0), run_time=0.5)
        circ = Circle(radius=R, color=WHITE, stroke_width=3)
        w1 = wedge(0, TAU / 4, BLUE)
        w2 = wedge(TAU / 4, TAU / 2, GREEN)
        w3 = wedge(TAU / 2, 3 * TAU / 4, RED)
        w4 = wedge(3 * TAU / 4, TAU, YELLOW)
        self.play(Create(circ), run_time=0.65)
        self.play(FadeIn(VGroup(w1, w2, w3, w4)), run_time=0.75)
        whole = Text("Whole circle = 100% of outcomes", font_size=26, color=YELLOW).to_edge(UP)
        self.play(FadeIn(whole), run_time=0.65)
        self.wait(max(0.01, d[1] - 0.65 - 0.75 - 0.65 - 0.5))

        self.play(FadeOut(whole), run_time=0.5)
        q = Text("Quarter sector → P = 1/4", font_size=30, color=GOLD).to_edge(UP)
        self.play(FadeIn(q), Indicate(w1, scale_factor=1.05), run_time=0.75)
        self.wait(max(0.01, d[2] - 0.75 - 0.5))

        self.play(FadeOut(q), run_time=0.5)
        cmp = Text("Double the sector → double the probability", font_size=26, color=TEAL).to_edge(UP)
        self.play(FadeIn(cmp), run_time=0.65)
        self.wait(max(0.01, d[3] - 0.65 - 0.5))

        self.play(FadeOut(cmp), run_time=0.5)
        sh = SurroundingRectangle(VGroup(w2, w3), color=WHITE, buff=0.15)
        self.play(Create(sh), run_time=0.55)
        self.wait(max(0.01, d[4] - 0.55 - 0.5))

        self.play(FadeOut(sh), run_time=0.5)
        sk = Text("Skinny slice = unlikely; wide slice = likely", font_size=26, color=ORANGE).to_edge(UP)
        self.play(FadeIn(sk), run_time=0.65)
        self.wait(max(0.01, d[5] - 0.65 - 0.5))

        self.play(FadeOut(sk), run_time=0.5)
        geom = MathTex(r"P=\frac{\text{sector area}}{\text{whole area}}", font_size=34, color=GREEN).shift(UP * 2.35)
        self.play(Write(geom), run_time=0.75)
        self.wait(max(0.01, d[6] - 0.75 - 0.5))

        self.play(FadeOut(geom), run_time=0.5)
        bias = Text("Real spinners can be biased — experiments still matter", font_size=24, color=RED).to_edge(UP)
        self.play(FadeIn(bias), run_time=0.65)
        self.wait(max(0.01, d[7] - 0.65 - 0.5))

        self.play(FadeOut(bias), run_time=0.5)
        lbl = Text("Label angles or fractions on each sector", font_size=26, color=BLUE_B).to_edge(UP)
        self.play(FadeIn(lbl), run_time=0.65)
        self.wait(max(0.01, d[8] - 0.65 - 0.5))

        self.play(FadeOut(lbl), run_time=0.5)
        fin = Text("Shaded area ÷ full circle = probability", font_size=30, color=PURPLE_A)
        self.play(FadeIn(fin), run_time=0.65)
        self.wait(max(0.01, d[9] - 0.65 - 0.5 - 0.55 - 0.5))

        self.play(
            FadeOut(fin),
            FadeOut(w1),
            FadeOut(w2),
            FadeOut(w3),
            FadeOut(w4),
            FadeOut(circ),
            run_time=0.55,
        )
        self.wait(0.5)
