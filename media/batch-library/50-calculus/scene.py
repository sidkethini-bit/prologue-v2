from manim import *
import numpy as np


class IntegralAreaScene(Scene):
    D = [6.048, 7.608, 5.616, 5.904, 6.456, 6.72, 6.36, 6.312]

    def construct(self):
        d = self.D
        sil = 0.55

        def f(x):
            return 0.55 * np.sqrt(np.clip(x, 0.01, 10)) + 0.35

        a, b = 0.6, 3.8

        # seg 0
        t0 = Text("Definite integral = signed area", font_size=38, color=GOLD).to_edge(UP, buff=0.35)
        s0 = Text("Between function and horizontal axis", font_size=26, color=WHITE).next_to(t0, DOWN, buff=0.2)
        self.play(Write(t0), FadeIn(s0), run_time=1.6)
        self.wait(max(0.05, d[0] - 1.6))
        self.play(FadeOut(t0), FadeOut(s0), run_time=sil)

        # seg 1 — bounded region
        axes = Axes(
            x_range=[0, 4.5, 1],
            y_range=[0, 3.5, 1],
            x_length=6.2,
            y_length=3.4,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.15)
        al = axes.get_axis_labels(x_label="x", y_label="y")
        graph = axes.plot(f, x_range=[0.15, 4.2], color=BLUE, stroke_width=3)
        v1 = DashedLine(axes.c2p(a, 0), axes.c2p(a, f(a)), color=YELLOW, stroke_width=2)
        v2 = DashedLine(axes.c2p(b, 0), axes.c2p(b, f(b)), color=YELLOW, stroke_width=2)
        cap = Text("Bounded by graph, axis, and vertical sides", font_size=24, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Create(axes), Write(al), run_time=1.2)
        self.play(Create(graph), run_time=1.0)
        self.play(Create(v1), Create(v2), Write(cap), run_time=1.5)
        self.wait(max(0.05, d[1] - 3.7))
        self.play(FadeOut(cap), run_time=sil)

        # seg 2 — fill rising (use polygon area)
        cap2 = Text("Imagine the region filling like liquid", font_size=26, color=TEAL).to_edge(DOWN, buff=0.3)
        xs = np.linspace(a, b, 80)
        top = [axes.c2p(x, f(x)) for x in xs]
        base_r = [axes.c2p(b, 0), axes.c2p(a, 0)]
        full_pts = base_r[::-1] + top
        region = Polygon(*full_pts, color=TEAL, fill_opacity=0, stroke_width=0)
        self.add(region)
        self.play(Write(cap2), run_time=1.0)

        def fill_up(m, alpha):
            m.set_fill(TEAL, opacity=0.65 * alpha)

        self.play(UpdateFromAlphaFunc(region, fill_up), run_time=2.0)
        self.wait(max(0.05, d[2] - 3.0))
        self.play(FadeOut(cap2), run_time=sil)

        # seg 3 — slice idea
        cap3 = Text("Each strip: height f(x) times width dx", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.3)
        strip = axes.get_riemann_rectangles(
            graph, x_range=[a, b], dx=0.35, color=YELLOW, fill_opacity=0.35, stroke_width=1,
        )
        self.play(Write(cap3), run_time=1.0)
        self.play(Create(strip), run_time=1.2)
        self.wait(max(0.05, d[3] - 2.2))
        self.play(FadeOut(cap3), FadeOut(strip), run_time=sil)

        # seg 4 — integral notation
        cap4 = Text("Stack from a to b → ∫ f(x) dx", font_size=28, color=GOLD).to_edge(DOWN, buff=0.3)
        form = MathTex(r"\int_a^b f(x)\,dx", font_size=40, color=GOLD).move_to(UP * 2.5)
        self.play(Write(cap4), run_time=1.0)
        self.play(Write(form), run_time=1.3)
        self.wait(max(0.05, d[4] - 2.3))
        self.play(FadeOut(cap4), run_time=sil)

        # seg 5 — positive f
        cap5 = Text("If f > 0 on [a,b], integral = geometric area", font_size=24, color=GREEN).to_edge(DOWN, buff=0.3)
        self.play(Write(cap5), run_time=1.2)
        self.wait(max(0.05, d[5] - 1.2))
        self.play(FadeOut(cap5), run_time=sil)

        # seg 6 — visual + notation
        cap6 = Text("Picture and notation describe the same accumulation", font_size=24, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap6), run_time=1.1)
        self.wait(max(0.05, d[6] - 1.1))
        self.play(FadeOut(cap6), FadeOut(form), run_time=sil)

        # seg 7
        fin = Text("Integral adds (height × width) along the interval", font_size=24, color=GOLD, line_spacing=1.05)
        fin.move_to(UP * 0.35)
        self.play(Write(fin), run_time=1.5)
        self.wait(max(0.05, d[7] - 1.5))
        self.play(
            FadeOut(fin), FadeOut(axes), FadeOut(al), FadeOut(graph),
            FadeOut(region), FadeOut(v1), FadeOut(v2),
            run_time=0.85,
        )
