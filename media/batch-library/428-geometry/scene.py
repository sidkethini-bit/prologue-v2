from manim import *
import numpy as np


class GenScene428(Scene):
    def construct(self):
        D = [5.4, 6.55, 5.54, 6.4, 5.28, 5.76, 5.18, 6.88] * 8
        title = Text("Vectors: position, displacement, addition", font_size=26, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)

        axes = NumberPlane(x_range=(-4, 4), y_range=(-3, 3), faded_line_ratio=0.35).scale(0.55).shift(DOWN * 0.35)
        O = Dot(axes.c2p(0, 0), color=WHITE)
        P = Dot(axes.c2p(2.5, 1.5), color=YELLOW)
        vpos = Arrow(axes.c2p(0, 0), axes.c2p(2.5, 1.5), buff=0, color=YELLOW, stroke_width=4)
        t1 = Text("Position vector: origin → point", font_size=24).next_to(title, DOWN, buff=0.35)
        rt = 1.15
        self.play(Write(t1), Create(axes), GrowFromCenter(O), GrowFromCenter(P), GrowArrow(vpos), run_time=rt)
        self.wait(D[1] - rt)

        Q = Dot(axes.c2p(1.0, -0.5), color=TEAL)
        disp = Arrow(axes.c2p(2.5, 1.5), axes.c2p(1.0, -0.5), buff=0, color=TEAL, stroke_width=4)
        t2 = Text("Displacement: start → end", font_size=24).next_to(title, DOWN, buff=0.35)
        rt = 1.1
        self.play(FadeOut(t1), Write(t2), GrowFromCenter(Q), GrowArrow(disp), run_time=rt)
        self.wait(D[2] - rt)

        u = Arrow(axes.c2p(0, 0), axes.c2p(1.8, 0.6), buff=0, color=GREEN, stroke_width=4)
        w = Arrow(axes.c2p(1.8, 0.6), axes.c2p(3.0, 1.6), buff=0, color=ORANGE, stroke_width=4)
        sumv = Arrow(axes.c2p(0, 0), axes.c2p(3.0, 1.6), buff=0, color=RED, stroke_width=4)
        t3 = Text("Head-to-tail: place tail of second at head of first", font_size=22).next_to(title, DOWN, buff=0.35)
        rt = 1.15
        self.play(FadeOut(t2), FadeOut(vpos), FadeOut(disp), FadeOut(P), FadeOut(Q), Write(t3), GrowArrow(u), GrowArrow(w), run_time=rt * 0.55)
        self.play(GrowArrow(sumv), run_time=rt * 0.45)
        self.wait(D[3] - rt)

        t4 = Text("Result runs from first tail to last head", font_size=24).next_to(title, DOWN, buff=0.35)
        rt = 0.95
        self.play(FadeOut(t3), Write(t4), run_time=rt)
        self.wait(D[4] - rt)

        para = Polygon(axes.c2p(0, 0), axes.c2p(1.8, 0.6), axes.c2p(3.0, 1.6), axes.c2p(1.2, 1.0), color=PURPLE, stroke_width=2, fill_opacity=0.12)
        t5 = Text("Parallelogram rule with common tail", font_size=24).next_to(title, DOWN, buff=0.35)
        rt = 1.05
        self.play(FadeOut(t4), Write(t5), Create(para), run_time=rt)
        self.wait(D[5] - rt)

        t6 = Text("Matches component-wise vector addition", font_size=24)
        rt = 0.95
        self.play(FadeOut(t5), FadeOut(para), Write(t6), run_time=rt)
        self.wait(D[6] - rt)

        self.play(FadeOut(t6), FadeOut(u), FadeOut(w), FadeOut(sumv), FadeOut(axes), FadeOut(O), FadeOut(title))
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text("Position & displacement are arrows; add head-to-tail or by parallelogram", font_size=22)
        rt = 1.0
        self.play(Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
