from manim import *
import numpy as np


class RelatedRatesConeScene(Scene):
    D = [5.81, 5.40, 6.58, 5.79, 6.51, 6.15, 7.78, 6.70, 5.71, 6.77]

    def construct(self):
        d = self.D
        sil = 0.55

        apex = np.array([0, 2.2, 0])
        bl = np.array([-2.1, -1.2, 0])
        br = np.array([2.1, -1.2, 0])
        cone_outline = Polygon(apex, bl, br, color=WHITE, stroke_width=3)
        cone_outline.set_fill(opacity=0)

        def water_poly(h):
            y = -1.2 + h
            y = min(y, 1.95)
            t = (y + 1.2) / (2.2 + 1.2)
            half_w = 2.1 * t
            return Polygon(
                np.array([-half_w, y, 0]),
                np.array([half_w, y, 0]),
                np.array([2.1, -1.2, 0]),
                np.array([-2.1, -1.2, 0]),
                color=BLUE,
                fill_color=BLUE,
                fill_opacity=0.35,
                stroke_width=2,
            )

        # seg 0
        t0 = Text("Related rates: filling cone", font_size=38, color=GOLD).to_edge(UP, buff=0.35)
        self.play(Write(t0), run_time=1.0)
        self.wait(max(0.05, d[0] - 1.0 - sil))
        self.play(FadeOut(t0), run_time=sil)

        w0 = water_poly(0.35)
        y0 = -1.2 + 0.35
        t0 = (y0 + 1.2) / 3.4
        hw0 = 2.1 * t0
        surf0 = Line(np.array([-hw0, y0, 0]), np.array([hw0, y0, 0]), color=TEAL, stroke_width=3)

        # seg 1
        cap1 = Text("Water rises inside an inverted cone", font_size=28, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Create(cone_outline), Write(cap1), run_time=1.5)
        self.wait(max(0.05, d[1] - 1.5 - sil))
        self.play(FadeOut(cap1), run_time=sil)

        # seg 2 similar inner cone
        cap2 = Text("Surface forms a smaller similar cone", font_size=26, color=BLUE).to_edge(DOWN, buff=0.28)
        self.play(Write(cap2), FadeIn(w0), Create(surf0), run_time=1.4)
        self.wait(max(0.05, d[2] - 1.4 - sil))
        self.play(FadeOut(cap2), run_time=sil)

        # seg 3 both grow
        cap3 = Text("Radius and depth increase together", font_size=28, color=GREEN).to_edge(DOWN, buff=0.3)
        w1 = water_poly(1.1)
        y1 = min(-1.2 + 1.1, 1.95)
        t1 = (y1 + 1.2) / 3.4
        hw1 = 2.1 * t1
        surf1 = Line(np.array([-hw1, y1, 0]), np.array([hw1, y1, 0]), color=TEAL, stroke_width=3)
        self.play(Write(cap3), run_time=0.9)
        self.play(Transform(w0, w1), Transform(surf0, surf1), run_time=1.2)
        self.wait(max(0.05, d[3] - 2.1 - sil))
        self.play(FadeOut(cap3), run_time=sil)

        # seg 4 similar triangles
        cap4 = Text("Similar triangles link r and h", font_size=28, color=YELLOW).to_edge(DOWN, buff=0.3)
        dash_l = DashedLine(apex, bl, color=GRAY, stroke_width=2)
        dash_r = DashedLine(apex, br, color=GRAY, stroke_width=2)
        self.play(Write(cap4), Create(dash_l), Create(dash_r), run_time=1.5)
        self.wait(max(0.05, d[4] - 1.5 - sil))
        self.play(FadeOut(cap4), run_time=sil)

        # seg 5 differentiate V
        cap5 = Text("Differentiate volume V with respect to time", font_size=26, color=TEAL).to_edge(DOWN, buff=0.28)
        vform = MathTex(r"V = \frac{1}{3}\pi r^2 h", font_size=36, color=TEAL).move_to(UP * 2.4)
        self.play(Write(cap5), Write(vform), run_time=1.6)
        self.wait(max(0.05, d[5] - 1.6 - sil))
        self.play(FadeOut(cap5), run_time=sil)

        # seg 6 chain
        cap6 = Text("Chain rule ties d V d t to d h d t", font_size=28, color=GOLD).to_edge(DOWN, buff=0.3)
        rel = MathTex(r"\frac{dV}{dt} = \pi r^2 \frac{dh}{dt} + \cdots", font_size=32, color=GOLD).move_to(UP * 2.4)
        self.play(Write(cap6), ReplacementTransform(vform, rel), run_time=1.7)
        self.wait(max(0.05, d[6] - 1.7 - sil))
        self.play(FadeOut(cap6), run_time=sil)

        # seg 7 narrow top
        cap7 = Text("Narrower cross sections fill height faster", font_size=26, color=ORANGE).to_edge(DOWN, buff=0.28)
        self.play(Write(cap7), run_time=1.1)
        self.wait(max(0.05, d[7] - 1.1 - sil))
        self.play(FadeOut(cap7), run_time=sil)

        # seg 8 diagram habit
        cap8 = Text("Always sketch variables on one diagram", font_size=26, color=WHITE).to_edge(DOWN, buff=0.28)
        self.play(Write(cap8), run_time=1.2)
        self.wait(max(0.05, d[8] - 1.2 - sil))
        self.play(FadeOut(cap8), FadeOut(rel), run_time=sil)

        # seg 9
        fin = Text("Implicit differentiation links the rates cleanly", font_size=26, color=GOLD).move_to(UP * 2.45)
        self.play(Write(fin), run_time=1.2)
        self.wait(max(0.05, d[9] - 1.2 - 1.0 - 0.5))
        self.play(
            FadeOut(fin),
            FadeOut(cone_outline),
            FadeOut(w0),
            FadeOut(surf0),
            FadeOut(dash_l),
            FadeOut(dash_r),
            run_time=1.0,
        )
        self.wait(0.5)
