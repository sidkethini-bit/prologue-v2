from manim import *


class GenScene418(Scene):
    def construct(self):
        D = [8.16, 8.95, 8.04, 7.51, 8.66, 7.63, 8.23, 6.81] * 8
        i = 0
        title = Text("Regular Polygons: Interior Angle Sum", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.75
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        def poly_scene(n, desc, shift=ORIGIN):
            p = RegularPolygon(n, radius=1.35, color=BLUE, stroke_width=3).shift(shift)
            f = MathTex(rf"( {n} - 2 )\times 180^\circ", font_size=26).shift(DOWN * 1.55 + shift)
            return VGroup(p, f, desc)

        cap = Text("Equilateral triangle: three sides", font_size=22).shift(DOWN * 2.05)
        g = poly_scene(3, cap)
        main = g
        rt = 1.35
        self.play(Create(main[0]), Write(main[1]), FadeIn(main[2]), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        cap2 = Text("Square: four equal sides", font_size=22).shift(DOWN * 2.05)
        g2 = poly_scene(4, cap2)
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        rt = 1.35
        self.play(Create(g2[0]), Write(g2[1]), FadeIn(g2[2]), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        main = g2
        cap3 = Text("Regular pentagon: five sides", font_size=22).shift(DOWN * 2.05)
        g3 = poly_scene(5, cap3)
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        rt = 1.35
        self.play(Create(g3[0]), Write(g3[1]), FadeIn(g3[2]), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        main = g3
        cap4 = Text("Regular hexagon: six sides", font_size=22).shift(DOWN * 2.05)
        g4 = poly_scene(6, cap4)
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        rt = 1.35
        self.play(Create(g4[0]), Write(g4[1]), FadeIn(g4[2]), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        main = g4
        cap5 = Text("Regular dodecagon: twelve sides", font_size=22).shift(DOWN * 2.05)
        g5 = poly_scene(12, cap5)
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        rt = 1.35
        self.play(Create(g5[0]), Write(g5[1]), FadeIn(g5[2]), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        main = g5
        gen = MathTex(r"\text{sum of interior angles}=(n-2)\times 180^\circ", font_size=24).shift(UP * 0.35)
        cap6 = Text("Same formula for any simple n-gon; n must match the drawn sides", font_size=22).shift(DOWN * 1.85)
        ex = Text("Examples: n=3 → 180°, n=4 → 360°, n=12 → 1800°", font_size=22).shift(DOWN * 0.15)
        g6 = VGroup(gen, cap6, ex)
        rt = 0.35
        self.play(FadeOut(main), run_time=rt)
        r0 = rt
        rt = 1.25
        self.play(Write(gen), FadeIn(cap6), FadeIn(ex), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        main = g6
        rt = 0.35
        self.play(FadeOut(VGroup(title, main)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "A regular n-gon’s interior angles sum to (n−2)·180°.\nAlways match n to the polygon you draw (triangle 3, square 4, …, dodecagon 12).",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.1
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
