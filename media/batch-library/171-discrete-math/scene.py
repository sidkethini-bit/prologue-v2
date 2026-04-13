from manim import *


class MinimumSpanningTreeScene(Scene):
    D = [6.0, 5.76, 5.712, 5.856, 5.28, 4.896, 6.384, 4.68, 4.896, 4.372]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Minimum spanning tree", font_size=34, color=BLUE).to_edge(UP, buff=0.12)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        pos = [LEFT * 1.8 + UP * 0.3, RIGHT * 1.8 + UP * 0.3, LEFT * 1.8 + DOWN * 0.9, RIGHT * 1.8 + DOWN * 0.9]
        dots = VGroup(*[Dot(p, radius=0.12, color=YELLOW) for p in pos])
        # edges with weights (all pairs for K4 simplified: show 5 edges)
        pairs_w = [(0, 1, "2"), (0, 2, "4"), (0, 3, "5"), (1, 2, "3"), (2, 3, "1")]
        edges = VGroup()
        wlabs = VGroup()
        for a, b, w in pairs_w:
            ln = Line(pos[a], pos[b], color=GRAY_B, stroke_width=3)
            mid = (pos[a] + pos[b]) / 2
            wt = Text(w, font_size=22, color=WHITE).move_to(mid + UP * 0.15)
            edges.add(ln)
            wlabs.add(wt)
        self.play(*[GrowFromCenter(d) for d in dots], run_time=0.55)
        self.play(*[Create(ed) for ed in edges], *[FadeIn(w) for w in wlabs], run_time=0.55)
        e += 1.1
        self.wseg(1, e)

        e = 0.0
        krus = Text("Kruskal: add cheapest edges, skip cycles", font_size=22, color=TEAL).to_edge(DOWN, buff=0.18)
        self.play(FadeIn(krus), run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        prim = Text("Prim: grow tree from a root", font_size=22, color=YELLOW).move_to(krus)
        self.play(ReplacementTransform(krus, prim), run_time=0.55)
        e += 0.55
        self.wseg(3, e)

        e = 0.0
        mst_idx = [4, 0, 1]
        for idx in mst_idx:
            self.play(edges[idx].animate.set_color(GREEN).set_stroke(width=5), run_time=0.55)
        e += 1.65
        self.wseg(4, e)

        e = 0.0
        self.play(Indicate(VGroup(*[edges[i] for i in mst_idx]), scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        cap = Text("Spans all vertices, minimum total weight", font_size=22, color=GREEN).move_to(prim)
        self.play(ReplacementTransform(prim, cap), run_time=0.5)
        e += 0.5
        self.wseg(6, e)

        e = 0.0
        self.play(Indicate(dots, scale_factor=1.1), run_time=0.55)
        self.play(Indicate(wlabs, scale_factor=1.05), run_time=0.55)
        e += 1.1
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(edges, scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Greedy backbone inside weighted graphs", font_size=24, color=GOLD).move_to(cap)
        self.play(ReplacementTransform(cap, fin), run_time=0.5)
        e += 0.5
        self.wseg(9, e)
        self.wait(0.5)
