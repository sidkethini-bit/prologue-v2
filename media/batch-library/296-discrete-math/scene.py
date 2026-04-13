from manim import *


class TopologicalSortScene(Scene):
    D = [6.816, 5.856, 5.76, 5.904, 5.736, 5.688, 5.328, 5.544, 5.328, 5.356]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Topological sort", font_size=38, color=BLUE).to_edge(UP, buff=0.12)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        # DAG: 0->1, 0->2, 1->3, 2->3
        pos = [LEFT * 2.0 + UP * 0.5, LEFT * 0.2 + UP * 0.9, LEFT * 0.2 + DOWN * 0.3, RIGHT * 2.0 + UP * 0.3]
        dots = VGroup(*[Dot(p, radius=0.13, color=YELLOW) for p in pos])
        arr = [(0, 1), (0, 2), (1, 3), (2, 3)]
        edges = VGroup()
        for a, b in arr:
            e0 = Arrow(pos[a], pos[b], buff=0.15, color=GRAY_B, stroke_width=3)
            edges.add(e0)
        self.play(*[GrowFromCenter(d) for d in dots], run_time=0.55)
        self.play(*[Create(x) for x in edges], run_time=0.55)
        e += 1.1
        self.wseg(1, e)

        e = 0.0
        seq = MathTex("\\text{order:}", "\\ldots", font_size=32).shift(DOWN * 2.0)
        self.play(Write(seq), run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        order = [0, 1, 2, 3]
        for idx in order:
            self.play(Indicate(dots[idx], color=GREEN, scale_factor=1.4), run_time=0.55)
        e += 2.2
        self.wseg(3, e)

        e = 0.0
        cap = Text("Pick a source with no incoming edges", font_size=24, color=TEAL).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(cap), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        self.play(Indicate(dots[0], scale_factor=1.35), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        self.play(Indicate(edges, scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        self.play(FadeOut(dots[0]), FadeOut(edges[0]), FadeOut(edges[1]), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(dots[1], scale_factor=1.3), Indicate(dots[2], scale_factor=1.3), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Peel sources until the DAG empties", font_size=24, color=GOLD).move_to(cap)
        self.play(ReplacementTransform(cap, fin), run_time=0.5)
        e += 0.5
        self.wseg(9, e)
        self.wait(0.5)
