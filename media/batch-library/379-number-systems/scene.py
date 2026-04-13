from manim import *


class MultiplesRingsScene(Scene):
    D = [6.35, 5.0, 5.53, 6.65, 6.2, 6.2, 5.0, 5.3, 6.2, 5.75]

    def construct(self):
        d = self.D
        a = Text("Multiples: skip counting on a line", font_size=32)
        self.play(Write(a), run_time=0.5)
        self.wait(d[0] - 0.5)

        self.play(FadeOut(a), run_time=0.5)
        nl = NumberLine(
            x_range=[0, 12, 1],
            length=11,
            include_numbers=True,
            font_size=22,
        ).shift(DOWN * 1.2)
        self.play(Create(nl), run_time=0.5)
        self.wait(d[1] - 0.5)

        hops = VGroup()
        for k in (1, 2, 3, 4):
            p0 = nl.n2p(3 * (k - 1))
            p1 = nl.n2p(3 * k)
            arr = Arrow(p0, p1, buff=0.05, color=BLUE)
            hops.add(arr)
        self.play(LaggedStart(*[GrowFromCenter(h) for h in hops], lag_ratio=0.35), run_time=0.5)
        dots3 = VGroup(*[Dot(nl.n2p(3 * m), color=YELLOW, radius=0.1) for m in range(1, 5)])
        self.play(FadeIn(dots3), run_time=0.5)
        self.wait(d[2] - 1.0)

        self.play(FadeOut(hops), run_time=0.5)
        center = nl.n2p(0) + UP * 1.85
        rings = VGroup()
        for m in (1, 2, 3, 4):
            r = np.linalg.norm(nl.n2p(3 * m) - center)
            c = Circle(radius=r, color=TEAL, stroke_width=2)
            c.move_to(center)
            rings.add(c)
        ring_note = Text("Each ring reaches the next multiple", font_size=24).to_edge(UP)
        self.play(Write(ring_note), LaggedStart(*[Create(c) for c in rings], lag_ratio=0.2), run_time=0.5)
        self.wait(d[3] - 0.5)

        self.play(FadeOut(ring_note), run_time=0.5)
        alg = MathTex("3k", font_size=44, color=BLUE).to_edge(UP)
        self.play(Write(alg), run_time=0.5)
        self.wait(d[4] - 0.5)

        self.play(FadeOut(alg), run_time=0.5)
        even_txt = Text("Even spacing: one step, one ring outward", font_size=26)
        even_txt.to_edge(UP)
        self.play(Write(even_txt), Indicate(rings[-1], scale_factor=1.05), run_time=0.5)
        self.wait(d[5] - 0.5)

        self.play(FadeOut(even_txt), FadeOut(rings), run_time=0.5)
        d2 = VGroup(*[Dot(nl.n2p(2 * m), color=GREEN, radius=0.09) for m in range(1, 7)])
        two_lbl = Text("Multiples of 2: every other tick", font_size=28, color=GREEN).to_edge(UP)
        self.play(Write(two_lbl), FadeIn(d2), run_time=0.5)
        self.wait(d[6] - 0.5)

        self.play(FadeOut(two_lbl), FadeOut(d2), run_time=0.5)
        fives = [5, 10]
        d5 = VGroup(*[Dot(nl.n2p(x), color=ORANGE, radius=0.1) for x in fives])
        five_lbl = Text("Multiples of 5: 5, 10, ...", font_size=28, color=ORANGE).to_edge(UP)
        self.play(Write(five_lbl), FadeIn(d5), run_time=0.5)
        self.wait(d[7] - 0.5)

        self.play(FadeOut(five_lbl), run_time=0.5)
        pat = Text("Patterns preview divisibility and factors", font_size=28)
        pat.to_edge(UP)
        self.play(Write(pat), run_time=0.5)
        self.wait(d[8] - 0.5)

        self.play(FadeOut(pat), run_time=0.5)
        fin = Text("Multiples = repeated same-size jumps from zero", font_size=26)
        self.play(Write(fin), run_time=0.5)
        self.wait(d[9] - 0.5)

        self.play(
            FadeOut(fin), FadeOut(d5), FadeOut(dots3), FadeOut(nl),
            run_time=0.5,
        )
        self.wait(0.5)
