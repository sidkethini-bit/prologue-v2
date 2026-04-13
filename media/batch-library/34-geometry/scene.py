from manim import *
import numpy as np


class GenScene34(Scene):
    def construct(self):
        D = [7.0, 6.79, 6.64, 5.76, 6.55, 6.67, 8.25, 6.93] * 8
        i = 0
        title = Text("Conic Sections from a Cone", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.75
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        apex = np.array([-2.6, 1.1, 0.0])
        bL = np.array([-3.5, -1.4, 0.0])
        bR = np.array([-1.7, -1.4, 0.0])
        left = Line(apex, bL, color=GRAY_A)
        right = Line(apex, bR, color=GRAY_A)
        base = Line(bL, bR, color=GRAY_A)
        cap = Text("Cone in side view: two generators meeting at the apex", font_size=22).shift(DOWN * 1.95)
        main = VGroup(left, right, base, cap)
        rt = 1.25
        self.play(Create(left), Create(right), Create(base), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        yc = -0.35
        cut = DashedLine(np.array([-3.35, yc, 0.0]), np.array([-1.85, yc, 0.0]), color=YELLOW)
        circ = Circle(radius=0.55, color=BLUE).shift(np.array([-2.6, -1.05, 0.0]))
        lab = Text("Horizontal slice → circle", font_size=22, color=BLUE).shift(UP * 0.35 + RIGHT * 2.2)
        main2 = VGroup(left, right, base, cut, circ, lab)
        rt = 0.35
        self.play(FadeOut(cap), run_time=rt)
        r0 = rt
        rt = 1.2
        self.play(Create(cut), Create(circ), FadeIn(lab), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        ell = Ellipse(width=1.45, height=0.85, color=TEAL).shift(np.array([-2.55, -1.0, 0.0])).rotate(-0.35)
        sl = DashedLine(np.array([-3.4, 0.35, 0.0]), np.array([-1.75, -1.55, 0.0]), color=YELLOW)
        lab2 = Text("Tilted slice → ellipse", font_size=22, color=TEAL).shift(UP * 0.35 + RIGHT * 2.2)
        main3 = VGroup(left, right, base, sl, ell, lab2)
        rt = 0.35
        self.play(FadeOut(VGroup(cut, circ, lab)), run_time=rt)
        r0 = rt
        rt = 1.2
        self.play(Create(sl), Create(ell), FadeIn(lab2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        para = VGroup(*[Line(np.array([-2.85 + 0.12 * k, -1.4 + 0.09 * k * k, 0.0]), np.array([-2.73 + 0.12 * k, -1.4 + 0.09 * k * k, 0.0]), color=PURPLE) for k in range(-6, 7)])
        sl2 = Line(np.array([-3.25, 1.0, 0.0]), np.array([-1.95, -1.45, 0.0]), color=YELLOW)
        lab3 = Text("Slice parallel to slant → parabola", font_size=22, color=PURPLE).shift(UP * 0.35 + RIGHT * 2.35)
        main4 = VGroup(left, right, base, sl2, para, lab3)
        rt = 0.35
        self.play(FadeOut(VGroup(sl, ell, lab2)), run_time=rt)
        r0 = rt
        rt = 1.25
        self.play(Create(sl2), Create(para), FadeIn(lab3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        hyp = VGroup(
            Line(np.array([-2.9, -0.2, 0.0]), np.array([-2.15, -1.35, 0.0]), color=MAROON),
            Line(np.array([-2.15, -1.35, 0.0]), np.array([-1.55, 0.15, 0.0]), color=MAROON),
        )
        sl3 = DashedLine(np.array([-3.35, 0.55, 0.0]), np.array([-1.55, -1.55, 0.0]), color=YELLOW)
        lab4 = Text("Steeper slice → hyperbola (two branches)", font_size=22, color=MAROON).shift(UP * 0.35 + RIGHT * 2.45)
        main5 = VGroup(left, right, base, sl3, hyp, lab4)
        rt = 0.35
        self.play(FadeOut(VGroup(sl2, para, lab3)), run_time=rt)
        r0 = rt
        rt = 1.2
        self.play(Create(sl3), Create(hyp), FadeIn(lab4), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        cmp = Text("Same cone: level → circle, tilt → ellipse, parallel to slant → parabola, steeper → hyperbola", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(VGroup(left, right, base, sl3, hyp, lab4)), run_time=rt)
        r0 = rt
        rt = 1.0
        self.play(FadeIn(cmp), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, cmp)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "Slicing a cone yields conics: horizontal → circle, tilted → ellipse,\nparallel to a slant generator → parabola, steeper → hyperbola.",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.1
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
