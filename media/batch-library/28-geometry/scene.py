from manim import *


class GenScene28(Scene):
    def construct(self):
        D = [7.1, 6.26, 5.35, 6.6, 6.98, 6.57, 6.0, 8.08] * 8
        i = 0
        title = Text("Circle Terminology: Radius, Diameter, Arcs", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.55
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        O = ORIGIN + DOWN * 0.15
        circ = Circle(radius=1.55, color=BLUE, stroke_width=4).move_to(O)
        od = Dot(O, color=YELLOW)
        ol = MathTex("O", font_size=24).next_to(od, DL, 0.1)
        cap = Text("Center O and the set of points at fixed distance r", font_size=22).to_edge(DOWN, buff=0.32)
        main = VGroup(circ, od, ol, cap)
        rt = 1.05
        self.play(Create(circ), FadeIn(od), Write(ol), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        P = O + 1.55 * RIGHT
        rad = Line(O, P, color=GREEN, stroke_width=4)
        rl = MathTex("r", font_size=24, color=GREEN).next_to(rad, UP, 0.12)
        cap2 = Text("Radius joins center to any point on the circle", font_size=22).to_edge(DOWN, buff=0.3)
        main2 = VGroup(main, rad, rl, cap2)
        rt = 0.35
        self.play(FadeOut(cap), run_time=rt)
        r0 = rt
        rt = 1.0
        self.play(Create(rad), Write(rl), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        Q = O + 1.55 * LEFT
        dia = Line(P, Q, color=ORANGE, stroke_width=4)
        dl = MathTex(r"d=2r", font_size=24, color=ORANGE).next_to(dia, UP, 0.18)
        cap3 = Text("Diameter stretches across through the center", font_size=22).to_edge(DOWN, buff=0.3)
        main3 = VGroup(main2, dia, dl, cap3)
        rt = 0.35
        self.play(FadeOut(cap2), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(Create(dia), Write(dl), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        a0, span = PI / 6, PI / 3
        mar = Arc(radius=1.55, start_angle=a0, angle=span, arc_center=O, color=PURPLE, stroke_width=5)
        ml = MathTex(r"60^\circ", font_size=22, color=PURPLE).next_to(O + 1.15 * np.array([np.cos(a0 + span / 2), np.sin(a0 + span / 2), 0]), UR, 0.08)
        cap4 = Text("Minor arc: central angle less than 180°", font_size=22).to_edge(DOWN, buff=0.3)
        main4 = VGroup(main3, mar, ml, cap4)
        rt = 0.35
        self.play(FadeOut(cap3), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(Create(mar), Write(ml), FadeIn(cap4), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        maj = Arc(radius=1.55, start_angle=a0 + span, angle=TAU - span, arc_center=O, color=RED, stroke_width=4)
        jl = MathTex(r"300^\circ", font_size=22, color=RED).next_to(O + LEFT * 1.1 + DOWN * 0.35, LEFT, 0.1)
        cap5 = Text("Major arc: the longer way around the circle", font_size=22).to_edge(DOWN, buff=0.28)
        main5 = VGroup(main4, maj, jl, cap5)
        rt = 0.35
        self.play(FadeOut(cap4), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(Create(maj), Write(jl), FadeIn(cap5), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        cf = MathTex(r"C=2\pi r", font_size=28).shift(UP * 1.45)
        sumt = Text("Radius r, diameter d = 2r; arcs in degrees; perimeter C = 2πr", font_size=22).to_edge(DOWN, buff=0.26)
        main6 = VGroup(main5, cf, sumt)
        rt = 0.35
        self.play(FadeOut(cap5), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(Write(cf), FadeIn(sumt), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, circ, od, ol, rad, rl, dia, dl, mar, ml, maj, jl, cf, sumt)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "A circle has center O, radius r, diameter d = 2r, minor and major arcs,\nand circumference C = 2πr around the full figure.",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.05
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
