from manim import *


class GraphTheoryIntroProScene(Scene):
    D = [6.384, 5.688, 6.144, 6.384, 6.192, 6.096, 6.024, 5.832, 5.976, 6.124]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Graph theory: vertices and edges", font_size=36, color=BLUE).to_edge(UP, buff=0.18)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        vpos = {
            "A": LEFT * 2.2 + UP * 0.45,
            "B": UP * 1.65,
            "C": RIGHT * 2.2 + UP * 0.45,
            "D": DOWN * 1.05,
        }
        labs = VGroup(
            *[
                Text(k, font_size=28, color=WHITE).next_to(vpos[k], UP if k != "D" else DOWN, buff=0.12)
                for k in vpos
            ]
        )
        dots = VGroup(*[Dot(vpos[k], radius=0.13, color=YELLOW) for k in vpos])
        self.play(FadeIn(labs), *[GrowFromCenter(d) for d in dots], run_time=0.6)
        e += 0.6
        self.wseg(1, e)

        e = 0.0
        edge_pairs = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "C")]
        edges = VGroup(*[Line(vpos[a], vpos[b], color=GRAY_B, stroke_width=4) for a, b in edge_pairs])
        self.play(*[Create(ed) for ed in edges], run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        cap = Text("A path avoids reusing edges along the walk", font_size=24, color=TEAL).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(cap), run_time=0.55)
        e += 0.55
        self.wseg(3, e)

        e = 0.0
        self.play(Indicate(edges[0], color=GREEN, scale_factor=1.02), run_time=0.55)
        self.play(Indicate(edges[1], color=GREEN, scale_factor=1.02), run_time=0.55)
        self.play(Indicate(edges[2], color=GREEN, scale_factor=1.02), run_time=0.55)
        e += 1.65
        self.wseg(4, e)

        e = 0.0
        cap2 = Text("A cycle returns to the start closing a loop", font_size=24, color=ORANGE).move_to(cap)
        self.play(ReplacementTransform(cap, cap2), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        for ed in [edges[0], edges[1], edges[2], edges[3]]:
            self.play(Indicate(ed, color=ORANGE, scale_factor=1.02), run_time=0.55)
        e += 2.2
        self.wseg(6, e)

        e = 0.0
        cap3 = Text("Paths explore; cycles reveal loops", font_size=26, color=WHITE).move_to(cap2)
        self.play(ReplacementTransform(cap2, cap3), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(VGroup(dots, edges), scale_factor=1.03), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Vertices, edges, paths, and cycles", font_size=28, color=GOLD).move_to(cap3)
        self.play(ReplacementTransform(cap3, fin), run_time=0.55)
        e += 0.55
        self.wseg(9, e)
        self.wait(0.5)
