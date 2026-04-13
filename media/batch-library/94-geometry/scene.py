from manim import *


class GenScene94(Scene):
    def construct(self):
        D = [6.43, 8.76, 6.0, 6.04, 6.16, 6.72, 7.24, 7.51] * 8
        title = Text("Cross-sections of solids (side views)", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)
        apex = UP * 1.8
        base_l, base_r = LEFT * 1.2 + DOWN * 1.2, RIGHT * 1.2 + DOWN * 1.2
        cone = Polygon(apex, base_l, base_r, color=ORANGE)
        y_s = -0.2
        cut_l, cut_r = LEFT * 0.5 + DOWN * y_s, RIGHT * 0.5 + DOWN * y_s
        seg = Line(cut_l, cut_r, color=YELLOW, stroke_width=4)
        ell = Ellipse(width=1.4, height=0.35, color=GREEN).move_to(DOWN * y_s)
        cap1 = Text("Cone: slice ⟂ axis → circle / ellipse", font_size=22).to_edge(DOWN, buff=0.35)
        g1 = VGroup(cone, seg, ell, cap1).shift(LEFT * 0.2)
        rt = 1.1
        self.play(Create(cone), Create(seg), Create(ell), Write(cap1), run_time=rt)
        self.wait(D[1] - rt)
        circ = Circle(radius=1.3, color=BLUE)
        hline = Line(LEFT * 1.3 + UP * 0.35, RIGHT * 1.3 + UP * 0.35, color=YELLOW, stroke_width=4)
        cap2 = Text("Sphere: planar slice → circle", font_size=22).to_edge(DOWN, buff=0.35)
        g2 = VGroup(circ, hline, cap2)
        rt = 1.0
        self.play(FadeOut(g1), Create(circ), Create(hline), Write(cap2), run_time=rt)
        self.wait(D[2] - rt)
        r = Rectangle(width=2.2, height=2.0, color=PURPLE).move_to(ORIGIN)
        yc = 0.25
        h2 = Line(LEFT * 1.1 + UP * yc, RIGHT * 1.1 + UP * yc, color=YELLOW, stroke_width=4)
        ell2 = Ellipse(width=2.2, height=0.4, color=GREEN).move_to(UP * yc)
        cap3 = Text("Cylinder: slice ⟂ axis → circle", font_size=22).to_edge(DOWN, buff=0.35)
        g3 = VGroup(r, h2, ell2, cap3)
        rt = 1.0
        self.play(FadeOut(g2), Create(r), Create(h2), Create(ell2), Write(cap3), run_time=rt)
        self.wait(D[3] - rt)
        note = Text(
            "Side views show how a plane cuts each solid;\nthe cross-section lies in that slicing plane.",
            font_size=22,
        )
        rt = 1.0
        self.play(FadeOut(g3), Write(note), run_time=rt)
        self.wait(D[4] - rt)
        note2 = Text(
            "Tilting the plane can change a circle into an ellipse\n(especially for cones and cylinders).",
            font_size=22,
        )
        rt = 1.0
        self.play(FadeOut(note), Write(note2), run_time=rt)
        self.wait(D[5] - rt)
        note3 = Text("Each solid has a different profile, but slices are always 2D shapes in the plane.", font_size=22)
        rt = 0.9
        self.play(FadeOut(note2), Write(note3), run_time=rt)
        self.wait(D[6] - rt)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text(
            "Cross-sections are 2D slices; side views explain\ncone, sphere, and cylinder cuts without full 3D.",
            font_size=22,
        )
        rt = 1.0
        self.play(FadeOut(note3), FadeOut(title), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
