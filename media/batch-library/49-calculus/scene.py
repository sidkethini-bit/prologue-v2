from manim import *
import numpy as np


class RiemannSumScene(Scene):
    D = [5.376, 5.304, 5.904, 5.736, 5.856, 5.664, 6.12, 5.568]

    def construct(self):
        d = self.D
        sil = 0.55

        def f(x):
            return 0.35 * (x - 1) ** 2 + 0.8

        axes = Axes(
            x_range=[0, 4.5, 1],
            y_range=[0, 4.5, 1],
            x_length=6.0,
            y_length=3.5,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.2)
        al = axes.get_axis_labels(x_label="x", y_label="y")
        graph = axes.plot(f, x_range=[0.2, 4.2], color=BLUE, stroke_width=3)

        # seg 0
        t0 = Text("Area under a curve", font_size=42, color=GOLD).to_edge(UP, buff=0.35)
        s0 = Text("Between the graph and the x-axis", font_size=26, color=WHITE).next_to(t0, DOWN, buff=0.25)
        self.play(Write(t0), FadeIn(s0), run_time=1.5)
        self.wait(max(0.05, d[0] - 1.5))
        self.play(FadeOut(t0), FadeOut(s0), run_time=sil)

        # seg 1 — show axes + curve
        self.play(Create(axes), Write(al), run_time=1.2)
        self.play(Create(graph), run_time=1.0)
        cap = Text("Slice into vertical rectangles", font_size=26, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap), run_time=1.0)
        self.wait(max(0.05, d[1] - 3.2))
        self.play(FadeOut(cap), run_time=sil)

        # seg 2 — first coarse riemann
        cap2 = Text("Width Δx, height from f at a sample point", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.35)
        rects_coarse = axes.get_riemann_rectangles(
            graph, x_range=[0.8, 3.8], dx=0.75, color=YELLOW, fill_opacity=0.45, stroke_width=1,
        )
        self.play(Write(cap2), run_time=0.9)
        self.play(Create(rects_coarse), run_time=1.4)
        self.wait(max(0.05, d[2] - 2.3))
        self.play(FadeOut(cap2), run_time=sil)

        # seg 3 — sum approximates area
        cap3 = Text("Sum of rectangle areas ≈ total area", font_size=24, color=GREEN).to_edge(DOWN, buff=0.35)
        self.play(Write(cap3), run_time=1.0)
        self.wait(max(0.05, d[3] - 1.0))
        self.play(FadeOut(cap3), run_time=sil)

        # seg 4 — finer partition
        cap4 = Text("More rectangles, each thinner—closer fit", font_size=24, color=WHITE).to_edge(DOWN, buff=0.35)
        rects_fine = axes.get_riemann_rectangles(
            graph, x_range=[0.8, 3.8], dx=0.28, color=TEAL, fill_opacity=0.5, stroke_width=0.8,
        )
        self.play(Write(cap4), run_time=0.95)
        self.play(FadeOut(rects_coarse), run_time=0.45)
        self.play(Create(rects_fine), run_time=1.05)
        self.wait(max(0.05, d[4] - 2.45))
        self.play(FadeOut(cap4), run_time=sil)

        # seg 5 — Riemann sum name
        cap5 = Text("This is a Riemann sum", font_size=32, color=GOLD).to_edge(DOWN, buff=0.35)
        self.play(Write(cap5), run_time=1.1)
        self.wait(max(0.05, d[5] - 1.1))
        self.play(FadeOut(cap5), run_time=sil)

        # seg 6 — limit
        cap6 = Text("As widths → 0, sum → exact area", font_size=26, color=GREEN).to_edge(DOWN, buff=0.35)
        rects_tiny = axes.get_riemann_rectangles(
            graph, x_range=[0.8, 3.8], dx=0.12, color=GREEN, fill_opacity=0.55, stroke_width=0.5,
        )
        self.play(Write(cap6), run_time=1.0)
        self.play(FadeOut(rects_fine), run_time=0.4)
        self.play(Create(rects_tiny), run_time=0.95)
        self.wait(max(0.05, d[6] - 2.35))
        self.play(FadeOut(cap6), run_time=sil)

        # seg 7 — recap
        fin = Text(
            "Riemann sums: curve → stacks of simple rectangles",
            font_size=24,
            color=GOLD,
            line_spacing=1.05,
        ).to_edge(UP, buff=0.4)
        self.play(Write(fin), run_time=1.4)
        self.wait(max(0.05, d[7] - 1.4))
        self.play(
            FadeOut(fin), FadeOut(axes), FadeOut(al), FadeOut(graph), FadeOut(rects_tiny),
            run_time=0.75,
        )
