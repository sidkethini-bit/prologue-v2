from manim import *


class FibonacciSpiralScene(Scene):
    D = [6.84, 6.36, 6.36, 5.82, 6.23, 6.16, 5.75, 6.02, 5.89, 6.06]

    def construct(self):
        d = self.D
        title = Text("Fibonacci and spirals", font_size=40, color=BLUE)
        title.to_edge(UP)
        rule = MathTex(r"F_n = F_{n-1} + F_{n-2}", font_size=36).next_to(title, DOWN)
        self.play(Write(title), run_time=0.85)
        self.play(Write(rule), run_time=0.95)
        self.wait(d[0] - 1.8)

        self.play(FadeOut(rule), run_time=0.5)
        seq = MathTex(r"1,\ 1,\ 2,\ 3,\ 5,\ 8,\ 13,\ \ldots", font_size=40).shift(UP * 0.8)
        self.play(Write(seq), run_time=1.0)
        self.wait(d[1] - 1.0 - 0.5)

        self.play(FadeOut(seq), run_time=0.5)
        u = 0.38
        centers_wh = [
            (0.5 * u, 0.5 * u, 1 * u),
            (1.5 * u, 0.5 * u, 1 * u),
            (1.0 * u, 2.0 * u, 2 * u),
            (-1.5 * u, 1.5 * u, 3 * u),
            (-0.5 * u, -2.5 * u, 5 * u),
        ]
        labs = ["1", "1", "2", "3", "5"]
        rects = VGroup()
        for (cx, cy, w), lb in zip(centers_wh, labs):
            r = Rectangle(width=w, height=w, color=YELLOW, stroke_width=3)
            r.move_to(RIGHT * cx + UP * cy)
            t = Text(lb, font_size=int(24 + w * 8)).move_to(r)
            rects.add(VGroup(r, t))
        grp = rects.copy().shift(LEFT * 0.2 + UP * 0.15)
        self.play(*[GrowFromCenter(x) for x in grp], run_time=1.1)
        self.wait(d[2] - 1.1 - 0.5)

        br = Brace(grp, RIGHT, color=GRAY)
        snug = Text("flush edges", font_size=26).next_to(br, RIGHT)
        self.play(Create(br), FadeIn(snug), run_time=0.85)
        self.wait(d[3] - 0.85 - 0.5)

        self.play(FadeOut(br), FadeOut(snug), run_time=0.5)
        sp_pts = [
            RIGHT * 2 * u + UP * 0.5 * u,
            RIGHT * 2 * u + UP * 3 * u,
            LEFT * 3 * u + UP * 3 * u,
            LEFT * 3 * u + DOWN * 5 * u,
            RIGHT * 2 * u + DOWN * 5 * u,
        ]
        dashed = VGroup()
        for a, b in zip(sp_pts, sp_pts[1:] + [sp_pts[0]]):
            dashed.add(DashedLine(a, b, color=ORANGE, stroke_width=2))
        dashed.shift(LEFT * 0.2 + UP * 0.15)
        cap = Text("Corner path ≈ golden spiral", font_size=28).to_edge(DOWN)
        self.play(Create(dashed), FadeIn(cap), run_time=0.95)
        self.wait(d[4] - 0.95 - 0.5)

        self.play(FadeOut(cap), run_time=0.5)
        nat = Text("Pine cones · sunflowers · shells", font_size=30, color=GREEN).to_edge(DOWN)
        self.play(FadeIn(nat), run_time=0.85)
        self.wait(d[5] - 0.85 - 0.5)

        self.play(FadeOut(nat), run_time=0.5)
        phi = MathTex(r"\frac{F_{n+1}}{F_n} \to \varphi", font_size=38).to_edge(DOWN)
        self.play(Write(phi), run_time=1.0)
        self.wait(d[6] - 1.0 - 0.5)

        self.play(FadeOut(phi), run_time=0.5)
        evo = Text("Efficient packing → similar curves in nature", font_size=28).to_edge(DOWN)
        self.play(FadeIn(evo), run_time=0.85)
        self.wait(d[7] - 0.85 - 0.5)

        self.play(FadeOut(evo), run_time=0.5)
        nu = Text("A pattern, not a universal law", font_size=30).to_edge(DOWN)
        self.play(FadeIn(nu), run_time=0.75)
        self.wait(d[8] - 0.75 - 0.5)

        self.play(FadeOut(nu), run_time=0.5)
        fin = Text("Learn the tiling first — then look outdoors", font_size=30, color=BLUE).to_edge(DOWN)
        self.play(Write(fin), run_time=0.9)
        self.wait(d[9] - 0.9 - 0.5)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
