from manim import *


class AdjacencyMatrixScene(Scene):
    D = [5.784, 5.976, 5.76, 5.208, 5.4, 5.688, 5.184, 4.848, 5.04, 4.612]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Adjacency matrix", font_size=38, color=BLUE).to_edge(UP, buff=0.12)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        gp = LEFT * 2.5 + DOWN * 0.15
        pos = [gp + UP * 0.9, gp + LEFT * 0.9 + DOWN * 0.35, gp + RIGHT * 0.9 + DOWN * 0.35]
        d = VGroup(*[Dot(p, radius=0.12, color=YELLOW) for p in pos])
        eg = VGroup(Line(pos[0], pos[1], color=GRAY_B, stroke_width=3), Line(pos[0], pos[2], color=GRAY_B, stroke_width=3))
        self.play(*[GrowFromCenter(x) for x in d], run_time=0.55)
        self.play(*[Create(x) for x in eg], run_time=0.55)
        e += 1.1
        self.wseg(1, e)

        e = 0.0
        cells = VGroup()
        origin = RIGHT * 0.8 + UP * 0.35
        n = 3
        sz = 0.55
        for i in range(n):
            for j in range(n):
                sq = Square(side_length=sz, stroke_width=2, color=WHITE).shift(origin + RIGHT * j * sz + DOWN * i * sz)
                cells.add(sq)
        self.play(*[Create(c) for c in cells], run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        ones = [(0, 1), (0, 2), (1, 0), (2, 0)]
        for (i, j) in ones:
            idx = i * n + j
            t = Text("1", font_size=28, color=GREEN).move_to(cells[idx].get_center())
            self.play(FadeIn(t), run_time=0.5)
        e += 2.0
        self.wseg(3, e)

        e = 0.0
        for i in range(n):
            idx = i * n + i
            t = Text("0", font_size=28, color=GRAY).move_to(cells[idx].get_center())
            self.play(FadeIn(t), run_time=0.45)
        e += 1.35
        self.wseg(4, e)

        e = 0.0
        self.play(Indicate(VGroup(d, eg), scale_factor=1.04), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        cap = Text("Symmetric for undirected graphs", font_size=26, color=TEAL).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(cap), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        self.play(Indicate(cells, scale_factor=1.02), run_time=0.5)
        e += 0.5
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(eg, scale_factor=1.03), run_time=0.5)
        e += 0.5
        self.wseg(8, e)

        e = 0.0
        fin = Text("Matrix encodes the edge relation", font_size=26, color=GOLD).move_to(cap)
        self.play(ReplacementTransform(cap, fin), run_time=0.5)
        e += 0.5
        self.wseg(9, e)
        self.wait(0.5)
