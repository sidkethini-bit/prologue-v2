from manim import *


class EulerHamiltonTraceScene(Scene):
    D = [6.696, 6.456, 5.832, 6.0, 6.456, 5.88, 6.864, 5.328, 5.688, 4.924]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Euler vs Hamiltonian routes", font_size=36, color=BLUE).to_edge(UP, buff=0.18)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        el = Text("Euler: every edge once", font_size=28, color=TEAL).next_to(title, DOWN, buff=0.2)
        self.play(FadeIn(el), run_time=0.55)
        e += 0.55
        self.wseg(1, e)

        e = 0.0
        pos_e = [LEFT * 3.0 + DOWN * 0.15 + RIGHT * i * 1.25 for i in range(5)]
        de = VGroup(*[Dot(p, radius=0.12, color=YELLOW) for p in pos_e])
        ee = VGroup(*[Line(pos_e[i], pos_e[i + 1], color=GRAY_B, stroke_width=4) for i in range(4)])
        self.play(*[GrowFromCenter(x) for x in de], run_time=0.55)
        self.play(*[Create(x) for x in ee], run_time=0.55)
        e += 1.1
        self.wseg(2, e)

        e = 0.0
        for ed in ee:
            self.play(Indicate(ed, color=GREEN, scale_factor=1.02), run_time=0.55)
        e += 2.2
        self.wseg(3, e)

        e = 0.0
        self.play(Indicate(VGroup(de, ee), scale_factor=1.04), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        hl = Text("Hamiltonian: every vertex once", font_size=26, color=ORANGE).shift(DOWN * 2.25)
        self.play(FadeIn(hl), run_time=0.55)
        pos_h = [RIGHT * 2.4 + UP * 0.85, RIGHT * 3.7 + DOWN * 0.55, RIGHT * 1.2 + DOWN * 0.55]
        dh = VGroup(*[Dot(p, radius=0.12, color=MAROON_B) for p in pos_h])
        eh = VGroup(
            Line(pos_h[0], pos_h[1], color=GRAY_B, stroke_width=4),
            Line(pos_h[1], pos_h[2], color=GRAY_B, stroke_width=4),
            Line(pos_h[2], pos_h[0], color=GRAY_B, stroke_width=4),
        )
        self.play(*[GrowFromCenter(x) for x in dh], *[Create(x) for x in eh], run_time=0.6)
        e += 1.15
        self.wseg(5, e)

        e = 0.0
        for j in [0, 1, 2]:
            self.play(Indicate(dh[j], color=ORANGE, scale_factor=1.25), run_time=0.55)
        e += 1.65
        self.wseg(6, e)

        e = 0.0
        mid = Text("Edges versus vertices — different goals", font_size=24).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(mid), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(VGroup(de, ee, dh, eh), scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Routing puzzles use both ideas", font_size=26, color=GREEN).move_to(hl)
        self.play(ReplacementTransform(hl, fin), FadeOut(mid), run_time=0.55)
        e += 0.55
        self.wseg(9, e)
        self.wait(0.5)
