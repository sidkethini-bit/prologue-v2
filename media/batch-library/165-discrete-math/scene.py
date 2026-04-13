from manim import *


class BfsDfsGraphScene(Scene):
    D = [5.976, 5.688, 6.072, 6.264, 5.832, 4.872, 6.192, 5.808, 5.376, 4.732]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("BFS versus DFS", font_size=38, color=BLUE).to_edge(UP, buff=0.15)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        # Graph: center s, ring of 4, one leaf
        s = ORIGIN + UP * 0.2
        pts = [s, LEFT * 1.5 + UP * 0.9, RIGHT * 1.5 + UP * 0.9, LEFT * 1.5 + DOWN * 0.9, RIGHT * 1.5 + DOWN * 0.9, DOWN * 1.9]
        dots = VGroup(*[Dot(p, radius=0.12, color=YELLOW) for p in pts])
        ed = [
            (0, 1),
            (0, 2),
            (0, 3),
            (0, 4),
            (3, 5),
        ]
        edges = VGroup(*[Line(pts[i], pts[j], color=GRAY_B, stroke_width=3) for i, j in ed])
        labs = Text("Start at center", font_size=24, color=TEAL).to_edge(DOWN, buff=0.22)
        self.play(*[GrowFromCenter(d) for d in dots], run_time=0.55)
        self.play(*[Create(x) for x in edges], run_time=0.55)
        self.play(FadeIn(labs), run_time=0.5)
        e += 1.6
        self.wseg(1, e)

        e = 0.0
        bfs = Text("BFS: layer by layer", font_size=26, color=GREEN).move_to(labs)
        self.play(ReplacementTransform(labs, bfs), run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        bfs_order = [0, 1, 2, 3, 4, 5]
        for idx in bfs_order:
            self.play(Indicate(dots[idx], color=GREEN, scale_factor=1.35), run_time=0.55)
        e += 3.3
        self.wseg(3, e)

        e = 0.0
        dfs = Text("DFS: go deep, then backtrack", font_size=26, color=ORANGE).move_to(bfs)
        self.play(ReplacementTransform(bfs, dfs), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        dfs_order = [0, 3, 5, 4, 1, 2]
        for idx in dfs_order:
            self.play(Indicate(dots[idx], color=ORANGE, scale_factor=1.35), run_time=0.5)
        e += 3.0
        self.wseg(5, e)

        e = 0.0
        cap = Text("BFS uses a broad frontier; DFS uses a deep stack", font_size=22, color=WHITE).move_to(dfs)
        self.play(ReplacementTransform(dfs, cap), run_time=0.5)
        e += 0.5
        self.wseg(6, e)

        e = 0.0
        self.play(Indicate(edges, scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(dots, scale_factor=1.06), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Pick the order that fits your problem", font_size=26, color=GOLD).move_to(cap)
        self.play(ReplacementTransform(cap, fin), run_time=0.5)
        e += 0.5
        self.wseg(9, e)
        self.wait(0.5)
