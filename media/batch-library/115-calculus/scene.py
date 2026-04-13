from manim import *
import numpy as np


class MeanValueTheoremScene(Scene):
    D = [5.98, 5.07, 6.72, 5.76, 6.27, 6.22, 7.49, 5.93, 6.03, 6.41]

    def construct(self):
        d = self.D
        sil = 0.55

        def f(x):
            return -(x - 2) ** 2 / 4 + 2.5

        def fp(x):
            return -(x - 2) / 2

        a, b = 0.5, 4.0
        c = 2.25
        m_tan = fp(c)

        axes = Axes(
            x_range=[0, 4.6, 1],
            y_range=[0, 3.2, 1],
            x_length=6.2,
            y_length=3.4,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.3)
        al = axes.get_axis_labels(x_label="x", y_label="y")
        graph = axes.plot(f, x_range=[0.15, 4.45], color=BLUE, stroke_width=3)

        pa, pb = axes.c2p(a, f(a)), axes.c2p(b, f(b))
        pc = axes.c2p(c, f(c))
        da, db = Dot(pa, color=YELLOW, radius=0.09), Dot(pb, color=YELLOW, radius=0.09)
        dc = Dot(pc, color=GREEN, radius=0.1)
        secant = Line(pa, pb, color=YELLOW, stroke_width=3)

        span = 2.8
        tan_line = Line(
            axes.c2p(c - span, f(c) - m_tan * span),
            axes.c2p(c + span, f(c) + m_tan * span),
            color=GREEN,
            stroke_width=3,
        )

        # seg 0
        t0 = Text("Mean Value Theorem", font_size=40, color=GOLD).to_edge(UP, buff=0.35)
        self.play(Write(t0), run_time=1.0)
        self.wait(max(0.05, d[0] - 1.0 - sil))
        self.play(FadeOut(t0), run_time=sil)

        # seg 1
        cap1 = Text("Smooth graph on a closed interval", font_size=28, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Create(axes), Write(al), Write(cap1), run_time=1.5)
        self.play(Create(graph), run_time=1.0)
        self.wait(max(0.05, d[1] - 2.5 - sil))
        self.play(FadeOut(cap1), run_time=sil)

        # seg 2 secant
        cap2 = Text("Secant through the endpoints", font_size=28, color=YELLOW).to_edge(DOWN, buff=0.3)
        lab_ab = MathTex(r"a,\ b", font_size=32, color=YELLOW).move_to(UP * 2.45)
        self.play(Write(cap2), FadeIn(da), FadeIn(db), Create(secant), Write(lab_ab), run_time=1.8)
        self.wait(max(0.05, d[2] - 1.8 - sil))
        self.play(FadeOut(cap2), run_time=sil)

        # seg 3 parallel idea
        cap3 = Text("Slide a tangent, keep it parallel to the secant", font_size=24, color=WHITE).to_edge(DOWN, buff=0.25)
        self.play(Write(cap3), run_time=1.2)
        self.wait(max(0.05, d[3] - 1.2 - sil))
        self.play(FadeOut(cap3), run_time=sil)

        # seg 4 match
        cap4 = Text("Some interior c matches the secant slope", font_size=26, color=GREEN).to_edge(DOWN, buff=0.28)
        self.play(Write(cap4), FadeIn(dc), Create(tan_line), run_time=1.6)
        self.wait(max(0.05, d[4] - 1.6 - sil))
        self.play(FadeOut(cap4), run_time=sil)

        # seg 5 formula
        cap5 = MathTex(r"f'(c) = \frac{f(b)-f(a)}{b-a}", font_size=34, color=GOLD).move_to(UP * 2.35)
        self.play(Write(cap5), run_time=1.5)
        self.wait(max(0.05, d[5] - 1.5 - sil))
        self.play(FadeOut(cap5), run_time=sil)

        # seg 6 hypotheses
        cap6 = Text("Needs continuity on closed, differentiability inside", font_size=24, color=TEAL).to_edge(DOWN, buff=0.25)
        self.play(Write(cap6), run_time=1.3)
        self.wait(max(0.05, d[6] - 1.3 - sil))
        self.play(FadeOut(cap6), run_time=sil)

        # seg 7 geometry
        cap7 = Text("Geometry: at least one parallel tangent", font_size=26, color=WHITE).to_edge(DOWN, buff=0.28)
        self.play(Write(cap7), Indicate(tan_line, scale_factor=1.02), run_time=1.3)
        self.wait(max(0.05, d[7] - 1.3 - sil))
        self.play(FadeOut(cap7), run_time=sil)

        # seg 8 proofs
        cap8 = Text("Feeds existence steps in many proofs", font_size=26, color=BLUE).to_edge(DOWN, buff=0.28)
        self.play(Write(cap8), run_time=1.1)
        self.wait(max(0.05, d[8] - 1.1 - sil))
        self.play(FadeOut(cap8), run_time=sil)

        # seg 9
        fin = Text("Secant direction finds a matching green tangent", font_size=26, color=GOLD).move_to(UP * 2.5)
        self.play(Write(fin), run_time=1.2)
        self.wait(max(0.05, d[9] - 1.2 - 1.0 - 0.5))
        self.play(
            FadeOut(fin),
            FadeOut(axes),
            FadeOut(al),
            FadeOut(graph),
            FadeOut(da),
            FadeOut(db),
            FadeOut(dc),
            FadeOut(secant),
            FadeOut(tan_line),
            FadeOut(lab_ab),
            run_time=1.0,
        )
        self.wait(0.5)
