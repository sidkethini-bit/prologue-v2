from manim import *


class GraphColoringScene(Scene):
    D = [6.12, 5.112, 6.024, 6.024, 6.312, 5.064, 6.312, 5.616, 4.728, 4.66]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Graph coloring", font_size=38, color=BLUE).to_edge(UP, buff=0.15)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        pos = [UP * 1.0, LEFT * 1.5 + DOWN * 0.2, RIGHT * 1.5 + DOWN * 0.2, DOWN * 1.5]
        dots = VGroup(*[Dot(p, radius=0.14, color=GRAY_B) for p in pos])
        ed = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]
        edges = VGroup(*[Line(pos[i], pos[j], color=GRAY_B, stroke_width=3) for i, j in ed])
        self.play(*[GrowFromCenter(d) for d in dots], run_time=0.55)
        self.play(*[Create(x) for x in edges], run_time=0.55)
        e += 1.1
        self.wseg(1, e)

        e = 0.0
        cols = [RED, GREEN, BLUE, RED]
        for i, c in enumerate(cols):
            self.play(Transform(dots[i], Dot(pos[i], radius=0.14, color=c)), run_time=0.5)
        e += 2.0
        self.wseg(2, e)

        e = 0.0
        self.play(Indicate(dots[0], scale_factor=1.25), run_time=0.55)
        self.play(Indicate(dots[1], scale_factor=1.25), run_time=0.55)
        e += 1.1
        self.wseg(3, e)

        e = 0.0
        cap = Text("Neighbors must differ: proper coloring", font_size=26, color=TEAL).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(cap), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        self.play(Indicate(edges, scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        self.play(Indicate(VGroup(*dots), scale_factor=1.06), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        cap2 = Text("Chromatic number: fewest colors needed", font_size=24, color=YELLOW).move_to(cap)
        self.play(ReplacementTransform(cap, cap2), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(dots, scale_factor=1.08), run_time=0.5)
        e += 0.5
        self.wseg(8, e)

        e = 0.0
        fin = Text("Scheduling and registers hide in colorings", font_size=22, color=GOLD).move_to(cap2)
        self.play(ReplacementTransform(cap2, fin), run_time=0.5)
        e += 0.5
        self.wseg(9, e)
        self.wait(0.5)
