from manim import *
import numpy as np


class GenScene260(Scene):
    def construct(self):
        D = [6.31, 7.41, 6.86, 6.93, 6.45, 5.59, 5.04, 6.52] * 8
        title = Text("Sphere Volume via Cavalieri", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)

        r = 1.4
        ax = Line(LEFT * 2.2, RIGHT * 2.2, color=GRAY).shift(DOWN * 1.5)
        sp = Arc(radius=r, start_angle=0, angle=PI, arc_center=ORIGIN + DOWN * 1.5, color=BLUE)
        hline = DashedLine(LEFT * 0.02 + UP * 0.4, RIGHT * 0.02 + UP * 0.4, color=YELLOW)
        yl = Text("height h slice", font_size=22).move_to(RIGHT * 2.5 + UP * 0.35)
        cap = Text("Radius at h: square root of (r squared minus h squared)", font_size=22).move_to(UP * 2.0)
        body = VGroup(ax, sp, hline, yl, cap)
        rt = 1.05
        self.play(Create(ax), Create(sp), Create(hline), Write(yl), Write(cap), run_time=rt)
        self.wait(D[1] - rt)

        cyl = Rectangle(width=2 * r, height=2 * r, color=GREEN).move_to(DOWN * 1.5 + RIGHT * 0.05)
        cone_tri = Polygon(cyl.get_top(), cyl.get_corner(DL), cyl.get_corner(DR), color=ORANGE, fill_opacity=0.25)
        cap2 = Text("Cylinder minus double cone: same cross-section area", font_size=22).move_to(UP * 2.0)
        rt = 1.0
        self.play(FadeOut(body), Create(cyl), Create(cone_tri), Write(cap2), run_time=rt)
        self.wait(D[2] - rt)

        same = Text("At each h, annulus width matches sphere disk radius squared", font_size=22).move_to(ORIGIN + UP * 0.2)
        rt = 0.9
        self.play(FadeOut(cyl), FadeOut(cone_tri), FadeOut(cap2), Write(same), run_time=rt)
        self.wait(D[3] - rt)

        v1 = Text("V_sphere = V_cylinder - V_cone_pair", font_size=22).move_to(UP * 0.35)
        v2 = Text("= pi r squared (2r) - one third pi r squared (2r)", font_size=22).next_to(v1, DOWN, buff=0.3)
        rt = 1.0
        self.play(FadeOut(same), Write(v1), Write(v2), run_time=rt)
        self.wait(D[4] - rt)

        v3 = Text("= 2 pi r cubed - two thirds pi r cubed", font_size=22).move_to(ORIGIN)
        rt = 0.85
        self.play(FadeOut(v1), FadeOut(v2), Write(v3), run_time=rt)
        self.wait(D[5] - rt)

        v4 = Text("= four thirds pi r cubed", font_size=24, color=YELLOW).move_to(DOWN * 0.15)
        rt = 0.85
        self.play(FadeOut(v3), Write(v4), run_time=rt)
        self.wait(D[6] - rt)

        prev = VGroup(title, v4)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text("Matching slice areas (Cavalieri) turns sphere volume into cylinder minus cone.", font_size=22)
        rt = 1.0
        self.play(FadeOut(prev), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
