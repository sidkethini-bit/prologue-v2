from manim import *
import numpy as np


class GenScene427(Scene):
    def construct(self):
        D = [6.76, 6.14, 5.88, 5.76, 6.19, 5.68, 6.33, 6.38] * 8
        title = Text("Perspective: vanishing point", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)

        hz = DashedLine(LEFT * 5.5 + UP * 0.35, RIGHT * 5.5 + UP * 0.35, color=GRAY)
        htxt = Text("Horizon line", font_size=22, color=GRAY).to_edge(UP).shift(DOWN * 0.9)
        rt = 0.95
        self.play(Create(hz), Write(htxt), run_time=rt)
        self.wait(D[1] - rt)

        vp = Dot(UP * 0.35 + RIGHT * 0.2, color=RED, radius=0.1)
        vpl = Text("Vanishing point", font_size=22, color=RED).next_to(vp, UR, buff=0.15)
        rt = 0.9
        self.play(FadeOut(htxt), GrowFromCenter(vp), Write(vpl), run_time=rt)
        self.wait(D[2] - rt)

        rails = VGroup()
        for s in np.linspace(-0.35, 0.35, 5):
            rails.add(Line(DOWN * 2.2 + LEFT * s * 3 + LEFT * 2.5, UP * 0.35 + RIGHT * 0.2, color=WHITE, stroke_width=2))
        cap = Text("Parallel rails appear to converge", font_size=22).next_to(title, DOWN, buff=0.35)
        rt = 1.2
        self.play(Write(cap), LaggedStart(*[Create(r) for r in rails], lag_ratio=0.15), run_time=rt)
        self.wait(D[3] - rt)

        tiles = VGroup()
        for i in range(4):
            y = -2.0 + i * 0.55
            w = 0.6 + i * 0.45
            tiles.add(Line(LEFT * w + DOWN * 2.2, RIGHT * w + np.array([0, y, 0]), color=TEAL, stroke_width=1.5))
        hall = Text("Hallway floor tiles share one VP", font_size=22).next_to(title, DOWN, buff=0.35)
        rt = 1.1
        self.play(FadeOut(cap), Write(hall), LaggedStart(*[Create(t) for t in tiles], lag_ratio=0.2), run_time=rt)
        self.wait(D[4] - rt)

        note = Text("Projection maps 3D parallels to 2D lines through VP", font_size=22).next_to(title, DOWN, buff=0.35)
        rt = 0.95
        self.play(FadeOut(hall), Write(note), run_time=rt)
        self.wait(D[5] - rt)

        multi = Text("Different families → different vanishing points", font_size=22)
        rt = 0.9
        self.play(FadeOut(note), Write(multi), run_time=rt)
        self.wait(D[6] - rt)

        self.play(FadeOut(multi), FadeOut(rails), FadeOut(tiles), FadeOut(vp), FadeOut(vpl), FadeOut(hz), FadeOut(title))
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text("Parallel lines in space meet at a vanishing point in the picture", font_size=22)
        rt = 1.0
        self.play(Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
