from manim import *


class GenScene429(Scene):
    def construct(self):
        D = [6.57, 7.22, 7.87, 6.74, 6.12, 7.34, 6.28, 9.33] * 8
        i = 0
        title = Text("Symmetry of Regular Polygons", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.55
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        tri = RegularPolygon(3, radius=1.35, color=BLUE, stroke_width=4).shift(LEFT * 0.1)
        sy3 = VGroup(*[DashedLine(2.2 * np.cos(a + PI / 2) * RIGHT + 2.2 * np.sin(a + PI / 2) * UP, 2.2 * np.cos(a + PI / 2 + PI) * RIGHT + 2.2 * np.sin(a + PI / 2 + PI) * UP, color=YELLOW) for a in [0, TAU / 3, 2 * TAU / 3]]).shift(tri.get_center())
        cap = Text("Equilateral triangle: 3 reflection lines, rotational order 3", font_size=22).to_edge(DOWN, buff=0.3)
        main = VGroup(tri, sy3, cap)
        rt = 1.1
        self.play(Create(tri), Create(sy3), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        sq = RegularPolygon(4, radius=1.35, color=GREEN, stroke_width=4).shift(RIGHT * 0.05)
        sy4 = VGroup(*[DashedLine(2.0 * (np.cos(a) * RIGHT + np.sin(a) * UP), 2.0 * (np.cos(a + PI) * RIGHT + np.sin(a + PI) * UP), color=YELLOW) for a in [0, PI / 4, PI / 2, 3 * PI / 4]]).shift(sq.get_center())
        cap2 = Text("Square: 4 symmetry lines, rotational symmetry order 4", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(Create(sq), Create(sy4), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        hx = RegularPolygon(6, radius=1.35, color=PURPLE, stroke_width=4)
        sy6 = VGroup(*[DashedLine(2.0 * np.array([np.cos(a), np.sin(a), 0]), 2.0 * np.array([np.cos(a + PI), np.sin(a + PI), 0]), color=YELLOW) for a in np.linspace(0, PI - PI / 6, 6)])
        cap3 = Text("Regular hexagon: 6 symmetry lines, rotational order 6", font_size=22).to_edge(DOWN, buff=0.3)
        main3 = VGroup(hx, sy6, cap3)
        rt = 0.35
        self.play(FadeOut(VGroup(sq, sy4, cap2)), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(Create(hx), Create(sy6), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        note = Text("Dashed lines are mirror axes through vertices or edge midpoints", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(main3), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(note), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rot = Text("Rotating by 360°/n maps the polygon onto itself", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(note), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(rot), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        cmp = Text(
            "Triangle → square → hexagon: more sides ⇒ more axes; regular n-gon has n mirror lines",
            font_size=22,
        ).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(rot), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(cmp), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, cmp)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "Regular polygons have reflection lines through vertices/edges and\nrotational symmetry of order n (360°/n rotations preserve the shape).",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.05
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
