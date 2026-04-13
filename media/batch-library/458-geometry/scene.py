from manim import *


class GenScene458(Scene):
    def construct(self):
        D = [6.02, 8.16, 10.75, 7.65, 5.06, 6.76, 11.16, 8.9] * 8
        i = 0
        p = 1.0
        title = Text("Parabola: Focus and Directrix", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.55
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        ax = Axes(x_range=[-3, 3, 1], y_range=[-2, 3, 1], x_length=5.8, y_length=3.8).shift(DOWN * 0.25)
        dir_ln = Line(ax.c2p(-3, -p), ax.c2p(3, -p), color=ORANGE, stroke_width=4)
        F = Dot(ax.c2p(0, p), color=RED)
        Fl = MathTex(r"F(0,p)", font_size=22, color=RED).next_to(F, UR, 0.12)
        dl = MathTex(r"y=-p", font_size=22, color=ORANGE).next_to(dir_ln, DOWN, 0.15)
        cap = Text("Horizontal directrix y = −p and focus (0, p) with p = 1", font_size=22).to_edge(DOWN, buff=0.3)
        main = VGroup(ax, dir_ln, F, Fl, dl, cap)
        rt = 1.15
        self.play(Create(ax), Create(dir_ln), FadeIn(F), Write(Fl), Write(dl), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        xs = [-2.0, 0.0, 2.0]
        dgrp = VGroup()
        pts = VGroup()
        for x in xs:
            y = x * x / (4 * p)
            P = Dot(ax.c2p(x, y), color=YELLOW)
            d1 = DashedLine(P.get_center(), ax.c2p(0, p), color=GREEN)
            d2 = DashedLine(P.get_center(), ax.c2p(x, -p), color=BLUE)
            pts.add(P)
            dgrp.add(d1, d2)
        cap2 = Text("Each sample point: dashed distance to F equals dashed distance to directrix", font_size=22).to_edge(DOWN, buff=0.28)
        main2 = VGroup(main, pts, dgrp, cap2)
        rt = 0.35
        self.play(FadeOut(cap), run_time=rt)
        r0 = rt
        rt = 1.2
        self.play(FadeIn(pts), Create(dgrp), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        para = ax.plot(lambda t: t * t / (4 * p), x_range=[-2.55, 2.55], color=PURPLE, stroke_width=3)
        cap3 = Text("Those distances stay equal along the full locus", font_size=22).to_edge(DOWN, buff=0.3)
        main3 = VGroup(ax, dir_ln, F, Fl, dl, pts, dgrp, para, cap3)
        rt = 0.35
        self.play(FadeOut(cap2), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(Create(para), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        eq = MathTex(r"y=\frac{x^2}{4p}", font_size=26).shift(UP * 1.35)
        cap4 = Text("With p = 1 this is y = x² / 4 (standard focus–directrix parabola)", font_size=22).to_edge(DOWN, buff=0.28)
        main4 = VGroup(main3, eq, cap4)
        rt = 0.35
        self.play(FadeOut(cap3), run_time=rt)
        r0 = rt
        rt = 1.0
        self.play(Write(eq), FadeIn(cap4), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        note = Text("Equal distances define the curve; algebra gives y = x²/(4p)", font_size=22).shift(UP * 0.05)
        main5 = VGroup(main4, note)
        rt = 0.35
        self.play(FadeOut(cap4), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(note), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        sumt = Text("Focus (0,1), directrix y = −1, parabola y = x²/4", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(VGroup(ax, dir_ln, F, Fl, dl, pts, dgrp, para, eq, note)), run_time=rt)
        r0 = rt
        rt = 0.9
        self.play(FadeIn(sumt), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, sumt)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "A parabola is the set of points equidistant from the focus and directrix;\nfor F = (0,1) and y = −1, the curve is y = x²/4.",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.05
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
