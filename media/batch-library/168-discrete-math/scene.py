from manim import *


class PlanarEulerFormulaScene(Scene):
    D = [5.424, 5.952, 6.72, 5.808, 5.568, 5.808, 5.64, 4.968, 5.16, 4.804]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Planar graphs and Euler's formula", font_size=32, color=BLUE).to_edge(UP, buff=0.12)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        # Square with one diagonal -> 4 vertices, 5 edges, 2 interior faces + outer
        p = [
            LEFT * 1.2 + UP * 0.9,
            RIGHT * 1.2 + UP * 0.9,
            RIGHT * 1.2 + DOWN * 0.9,
            LEFT * 1.2 + DOWN * 0.9,
        ]
        dverts = VGroup(*[Dot(pt, radius=0.11, color=YELLOW) for pt in p])
        egs = VGroup(
            Line(p[0], p[1], color=GRAY_B, stroke_width=3),
            Line(p[1], p[2], color=GRAY_B, stroke_width=3),
            Line(p[2], p[3], color=GRAY_B, stroke_width=3),
            Line(p[3], p[0], color=GRAY_B, stroke_width=3),
            Line(p[0], p[2], color=GRAY_B, stroke_width=3),
        )
        self.play(*[GrowFromCenter(d) for d in dverts], run_time=0.55)
        self.play(*[Create(x) for x in egs], run_time=0.55)
        e += 1.1
        self.wseg(1, e)

        e = 0.0
        form = MathTex("v", "-", "e", "+", "f", "=", "2", font_size=44).shift(UP * 2.35)
        self.play(Write(form), run_time=0.6)
        e += 0.6
        self.wseg(2, e)

        e = 0.0
        cnt = MathTex("4", "-", "5", "+", "3", "=", "2", font_size=38, color=GREEN).next_to(form, DOWN, buff=0.35)
        self.play(Write(cnt), run_time=0.55)
        e += 0.55
        self.wseg(3, e)

        e = 0.0
        self.play(Indicate(dverts, scale_factor=1.15), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        self.play(Indicate(egs, scale_factor=1.03), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        self.play(Indicate(VGroup(dverts, egs), scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        cap = Text("Outer region counts as a face", font_size=24, color=TEAL).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(cap), run_time=0.5)
        e += 0.5
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(form, scale_factor=1.05), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Connected planar: v minus e plus f equals two", font_size=22, color=GOLD).move_to(cap)
        self.play(ReplacementTransform(cap, fin), run_time=0.5)
        e += 0.5
        self.wseg(9, e)
        self.wait(0.5)
