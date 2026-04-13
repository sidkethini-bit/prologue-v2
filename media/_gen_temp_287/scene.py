from manim import *


class SamplingDesignsGridScene(Scene):
    D = [6.600, 6.720, 7.608, 6.216, 6.864, 6.696, 7.416, 6.192, 7.632, 6.720]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        rows, cols = 8, 10
        cell = 0.38
        origin = LEFT * (cols * cell / 2) + UP * (rows * cell / 2)
        grid = VGroup()
        for r in range(rows):
            for c in range(cols):
                sq = Square(side_length=cell * 0.92, color=GRAY_B, stroke_width=1.5, fill_opacity=0.12)
                sq.move_to(origin + RIGHT * (c + 0.5) * cell + DOWN * (r + 0.5) * cell)
                grid.add(sq)

        colors = [BLUE, TEAL, GREEN, YELLOW]

        e = 0.0
        title = Text("Sampling designs on a population grid", font_size=32, color=GOLD).to_edge(UP, buff=0.2)
        self.play(Write(title), run_time=0.65)
        e += 0.65
        self.wseg(0, e)

        e = 0.0
        self.play(FadeIn(grid), run_time=0.85)
        e += 0.85
        self.wseg(1, e)

        e = 0.0
        anims = []
        for r in range(rows):
            colr = colors[r % len(colors)]
            for c in range(cols):
                anims.append(grid[r * cols + c].animate.set_fill(colr, 0.5).set_stroke(colr, 2))
        self.play(*anims, run_time=1.15)
        e += 1.15
        ls = Text("Stratified: layers, sample inside each", font_size=24, color=WHITE).to_edge(DOWN, buff=0.2)
        self.play(Write(ls), run_time=0.65)
        e += 0.65
        self.wseg(2, e)

        e = 0.0
        self.play(
            FadeOut(ls),
            *[g.animate.set_fill(opacity=0.12).set_stroke(GRAY_B, 1.5) for g in grid],
            run_time=0.6,
        )
        e += 0.6
        self.wseg(3, e)

        e = 0.0
        cl_anims = []
        blocks = [(1, 1), (5, 3), (2, 6)]
        for br, bc in blocks:
            for dr in range(2):
                for dc in range(2):
                    idx = (br + dr) * cols + (bc + dc)
                    if 0 <= idx < len(grid):
                        cl_anims.append(grid[idx].animate.set_fill(RED, 0.6).set_stroke(RED, 2))
        self.play(*cl_anims, run_time=0.75)
        e += 0.75
        lc = Text("Cluster: take entire chosen blocks", font_size=24, color=WHITE).to_edge(DOWN, buff=0.2)
        self.play(Write(lc), run_time=0.65)
        e += 0.65
        self.wseg(4, e)

        e = 0.0
        self.play(FadeOut(lc), *[g.animate.set_fill(opacity=0.12).set_stroke(GRAY_B, 1.5) for g in grid], run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        step = 3
        start = 1
        sy = []
        for r in range(start, rows, step):
            for c in range(cols):
                sy.append(grid[r * cols + c].animate.set_fill(PURPLE, 0.55).set_stroke(PURPLE, 2))
        self.play(*sy, run_time=0.9)
        e += 0.9
        lt = Text("Systematic: every k-th row after a random start", font_size=24, color=WHITE).to_edge(DOWN, buff=0.2)
        self.play(Write(lt), run_time=0.65)
        e += 0.65
        self.wseg(6, e)

        e = 0.0
        self.play(FadeOut(lt), *[g.animate.set_fill(opacity=0.12).set_stroke(GRAY_B, 1.5) for g in grid], run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        sumt = Text("Stratified balances groups; cluster saves travel; systematic is simple", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.18)
        self.play(FadeIn(sumt), run_time=0.75)
        e += 0.75
        self.play(Indicate(grid, scale_factor=1.01), run_time=0.65)
        e += 0.65
        self.wseg(8, e)

        e = 0.0
        fin = Text("Match design to cost and known population structure", font_size=24, color=GOLD).move_to(sumt)
        self.play(Transform(sumt, fin), run_time=0.65)
        e += 0.65
        self.play(Indicate(title, scale_factor=1.02), run_time=0.65)
        e += 0.65
        self.wseg(9, e)
        self.wait(0.5)
