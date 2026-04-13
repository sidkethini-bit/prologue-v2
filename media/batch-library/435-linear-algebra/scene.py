from manim import *
import numpy as np


class ColumnSpace435Scene(Scene):
    D = [5.16, 5.04, 4.97, 4.85, 5.33, 5.02, 5.31, 4.92, 5.14, 5.16]

    def construct(self):
        d = self.D
        t0 = Text("Column space of A", font_size=42, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.52).to_edge(UP), run_time=0.55)
        c1 = Text("Each column is A times a basis vector", font_size=26).next_to(t0, DOWN, buff=0.35)
        self.play(FadeIn(c1), run_time=0.55)
        self.wait(d[1] - 0.55 - 0.55)

        self.play(FadeOut(c1), run_time=0.5)
        c2 = Text("Combinations of columns fill the column space", font_size=26)
        c2.next_to(t0, DOWN, buff=0.35)
        self.play(Write(c2), run_time=0.6)
        self.wait(d[2] - 0.5 - 0.6)

        self.play(FadeOut(c2), run_time=0.5)
        ax = Axes(x_range=(-0.5, 3.5), y_range=(-0.5, 3.5), x_length=5, y_length=5).shift(DOWN * 0.2)
        a1 = Arrow(ax.c2p(0, 0), ax.c2p(2.2, 0.9), buff=0, color=GREEN, stroke_width=5)
        a2 = Arrow(ax.c2p(0, 0), ax.c2p(0.8, 2.0), buff=0, color=ORANGE, stroke_width=5)
        self.play(Create(ax), GrowFromCenter(a1), GrowFromCenter(a2), run_time=0.85)
        self.wait(d[3] - 0.5 - 0.85)

        self.play(FadeOut(ax), FadeOut(a1), FadeOut(a2), run_time=0.5)
        mx = MathTex(r"A\mathbf{x}", font_size=48, color=YELLOW)
        mx.next_to(t0, DOWN, buff=0.5)
        self.play(Write(mx), run_time=0.55)
        self.wait(d[4] - 0.5 - 0.55)

        self.play(FadeOut(mx), run_time=0.5)
        ax2 = Axes(x_range=(-0.5, 3.5), y_range=(-0.5, 3.5), x_length=5, y_length=5).shift(DOWN * 0.2)
        a1b = Arrow(ax2.c2p(0, 0), ax2.c2p(2.2, 0.9), buff=0, color=GREEN, stroke_width=4)
        a2b = Arrow(ax2.c2p(0, 0), ax2.c2p(0.8, 2.0), buff=0, color=ORANGE, stroke_width=4)
        span = Line(ax2.c2p(0, 0), ax2.c2p(2.8, 2.6), color=GRAY, stroke_width=2)
        self.play(Create(ax2), GrowFromCenter(a1b), GrowFromCenter(a2b), Create(span), run_time=0.85)
        self.wait(d[5] - 0.5 - 0.85)

        self.play(FadeOut(span), FadeOut(a1b), FadeOut(a2b), FadeOut(ax2), run_time=0.5)
        low = Text("Dependent columns: column space is a line", font_size=24, color=RED)
        low.next_to(t0, DOWN, buff=0.35)
        ax3 = NumberLine(x_range=[-3, 3], length=5).shift(DOWN * 0.5)
        arr = Arrow(ax3.n2p(0), ax3.n2p(2.2), buff=0, color=GREEN, stroke_width=5)
        self.play(Write(low), Create(ax3), GrowFromCenter(arr), run_time=0.75)
        self.wait(d[6] - 0.5 - 0.75)

        self.play(FadeOut(low), FadeOut(ax3), FadeOut(arr), run_time=0.5)
        full = Text("Full rank: columns span the plane", font_size=28, color=TEAL)
        full.next_to(t0, DOWN, buff=0.35)
        self.play(FadeIn(full), run_time=0.55)
        self.wait(d[7] - 0.5 - 0.55)

        self.play(FadeOut(full), run_time=0.5)
        hit = Text("Only targets in the column space are hit", font_size=26)
        hit.next_to(t0, DOWN, buff=0.35)
        self.play(Write(hit), run_time=0.55)
        self.wait(d[8] - 0.5 - 0.55)

        self.play(FadeOut(hit), run_time=0.5)
        fin = Text("Column space = image of the transformation", font_size=26, color=GOLD)
        fin.next_to(t0, DOWN, buff=0.35)
        self.play(Write(fin), run_time=0.6)
        self.wait(d[9] - 0.5 - 0.6)

        self.play(FadeOut(fin), FadeOut(t0), run_time=0.5)
        self.wait(0.5)
