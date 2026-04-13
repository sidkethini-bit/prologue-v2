from manim import *


class ArcLength125Scene(Scene):
    D = [6.99, 7.44, 6.00, 6.00, 6.00, 6.39, 7.11, 7.01, 5.62, 6.72]

    def construct(self):
        d = self.D

        title = Text("Arc length from short straight pieces", font_size=36, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(title.animate.scale(0.78).to_edge(UP), run_time=0.55)
        idea = Text("Approximate a smooth curve with many short chords", font_size=28).shift(UP * 0.85)
        self.play(FadeIn(idea), run_time=0.65)
        self.wait(d[1] - 0.55 - 0.65)

        self.play(FadeOut(idea), run_time=0.5)
        axes = Axes(
            x_range=[-2.2, 2.2, 1],
            y_range=[-0.3, 2.2, 0.5],
            x_length=6,
            y_length=3.2,
            axis_config={"include_numbers": False, "color": GREY_B},
        ).shift(DOWN * 0.25)
        curve = axes.plot(lambda x: 0.35 * x**2, x_range=[-2, 2], color=BLUE, stroke_width=3)
        xs = np.linspace(-2, 2, 9)
        pts = [axes.c2p(x, 0.35 * x**2) for x in xs]
        chords = VGroup(*[Line(pts[i], pts[i + 1], color=YELLOW, stroke_width=2) for i in range(len(pts) - 1)])
        self.play(Create(axes), Create(curve), run_time=0.65)
        self.play(Create(chords), run_time=0.85)
        self.wait(d[2] - 0.5 - 0.65 - 0.85)

        dist = Text("Each chord length comes from horizontal and vertical differences", font_size=24).to_edge(DOWN).shift(UP * 0.45)
        self.play(Write(dist), run_time=0.65)
        self.wait(d[3] - 0.65)

        self.play(FadeOut(dist), run_time=0.5)
        more = Text("More chords hug the curve more tightly", font_size=26).to_edge(DOWN).shift(UP * 0.45)
        self.play(FadeIn(more), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.65)

        self.play(FadeOut(more), run_time=0.5)
        lim = MathTex(r"L \approx \sum \sqrt{(\Delta x)^2+(\Delta y)^2}", font_size=30).shift(DOWN * 1.45)
        self.play(Write(lim), run_time=0.65)
        self.wait(d[5] - 0.5 - 0.65)

        nl = NumberLine(x_range=[0, 5, 1], length=5, include_numbers=False, color=GREY).shift(DOWN * 1.15)
        lengths = [np.linalg.norm(np.array(pts[i + 1]) - np.array(pts[i])) for i in range(len(pts) - 1)]
        tot = sum(lengths)
        straight_pieces = VGroup()
        acc = 0.0
        for L in lengths:
            a = nl.n2p(5 * acc / tot)
            b = nl.n2p(5 * (acc + L) / tot)
            straight_pieces.add(Line(a, b, color=YELLOW, stroke_width=3))
            acc += L
        self.play(FadeOut(lim), run_time=0.5)
        self.play(Create(nl), run_time=0.55)
        self.play(Transform(chords, straight_pieces), run_time=1.0)
        self.wait(d[6] - 0.5 - 0.55 - 1.0)

        integ = MathTex(r"L=\int\sqrt{1+(y')^2}\,dx", font_size=28).to_corner(UR).shift(DOWN * 0.4 + LEFT * 0.2)
        self.play(Write(integ), run_time=0.65)
        self.wait(d[7] - 0.65)

        self.play(FadeOut(integ), run_time=0.5)
        r3 = Text("The same chord idea extends to curves in space", font_size=24).shift(UP * 1.05)
        self.play(FadeIn(r3), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(r3), run_time=0.5)
        fin = Text("Tiny straight segments build intuition for arc length", font_size=26).shift(UP * 1.05)
        self.play(Write(fin), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(FadeOut(fin), FadeOut(chords), FadeOut(nl), FadeOut(curve), FadeOut(axes), FadeOut(title), run_time=0.65)
        self.wait(0.5)
