from manim import *


class IQRNumberLineScene(Scene):
    D = [7.008, 5.952, 6.984, 6.120, 6.096, 6.744, 6.936, 5.856, 6.792, 6.408]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        vals = [2, 3, 4, 5, 6, 7, 8, 9, 11, 14]
        nl = NumberLine(
            x_range=[0, 16, 2],
            length=9,
            include_numbers=True,
            font_size=24,
        ).shift(DOWN * 0.5)

        dots = VGroup()
        for v in vals:
            dots.add(Dot(nl.n2p(v), color=BLUE, radius=0.09))

        q1, q2, q3 = 4.5, 6.5, 8.5

        e = 0.0
        title = Text("Interquartile range on sorted data", font_size=34, color=GOLD).to_edge(UP, buff=0.2)
        self.play(Write(title), run_time=0.65)
        e += 0.65
        self.wseg(0, e)

        e = 0.0
        self.play(Create(nl), run_time=0.75)
        e += 0.75
        self.play(*[FadeIn(d) for d in dots], run_time=0.85)
        e += 0.85
        self.wseg(1, e)

        e = 0.0
        m2 = Triangle(color=YELLOW, fill_opacity=1, stroke_width=0).scale(0.12).rotate(PI)
        m2.move_to(nl.n2p(q2) + UP * 0.35)
        l2 = Text("Q2 median", font_size=24, color=YELLOW).next_to(m2, UP, buff=0.12)
        self.play(FadeIn(m2), Write(l2), run_time=0.7)
        e += 0.7
        self.wseg(2, e)

        e = 0.0
        m1 = Triangle(color=GREEN, fill_opacity=1, stroke_width=0).scale(0.12).rotate(PI)
        m1.move_to(nl.n2p(q1) + UP * 0.35)
        l1 = Text("Q1", font_size=24, color=GREEN).next_to(m1, UP, buff=0.12)
        self.play(FadeIn(m1), Write(l1), run_time=0.65)
        e += 0.65
        self.wseg(3, e)

        e = 0.0
        m3 = Triangle(color=ORANGE, fill_opacity=1, stroke_width=0).scale(0.12).rotate(PI)
        m3.move_to(nl.n2p(q3) + UP * 0.35)
        l3 = Text("Q3", font_size=24, color=ORANGE).next_to(m3, UP, buff=0.12)
        self.play(FadeIn(m3), Write(l3), run_time=0.65)
        e += 0.65
        self.wseg(4, e)

        e = 0.0
        seg = Line(nl.n2p(q1), nl.n2p(q3), color=WHITE, stroke_width=6)
        seg.shift(UP * 0.08)
        self.play(Create(seg), run_time=0.55)
        e += 0.55
        self.play(Indicate(seg, scale_factor=1.05), run_time=0.6)
        e += 0.6
        self.wseg(5, e)

        e = 0.0
        br = Brace(Line(nl.n2p(q1) + DOWN * 0.55, nl.n2p(q3) + DOWN * 0.55), DOWN, color=WHITE)
        iq = Text("IQR = Q3 − Q1", font_size=26, color=TEAL).next_to(br, DOWN, buff=0.15)
        self.play(GrowFromCenter(br), Write(iq), run_time=0.75)
        e += 0.75
        self.wseg(6, e)

        e = 0.0
        note = Text("IQR ignores extremes beyond quartiles", font_size=24, color=WHITE).to_edge(DOWN, buff=0.25)
        self.play(Write(note), run_time=0.6)
        e += 0.6
        self.play(Indicate(dots[0], scale_factor=1.5), Indicate(dots[-1], scale_factor=1.5), run_time=0.65)
        e += 0.65
        self.wseg(7, e)

        e = 0.0
        bx = Text("Box plot encodes this middle box", font_size=24, color=BLUE).move_to(note)
        self.play(Transform(note, bx), run_time=0.65)
        e += 0.65
        self.wseg(8, e)

        e = 0.0
        fin = Text("Quartiles locate median and middle 50%", font_size=26, color=GOLD).move_to(note)
        self.play(Transform(note, fin), run_time=0.65)
        e += 0.65
        self.play(Indicate(VGroup(m1, m2, m3), scale_factor=1.1), run_time=0.65)
        e += 0.65
        self.wseg(9, e)
        self.wait(0.5)
