from manim import *


class ChangeBasis131Scene(Scene):
    D = [7.25, 6.29, 6.29, 6.05, 5.83, 6.48, 6.24, 5.88, 7.44, 6.58]

    def construct(self):
        d = self.D
        u = 0.0
        title = Text("Change of basis: two grids, one vector", font_size=34, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        g1 = NumberPlane(x_range=[-3, 3], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.35}).scale(0.55).shift(DOWN * 0.25)
        g2 = NumberPlane(x_range=[-3, 3], y_range=[-3, 3], background_line_style={"stroke_color": BLUE, "stroke_opacity": 0.28}).scale(0.55).rotate(28 * DEGREES).shift(DOWN * 0.25)
        self.play(Create(g1), run_time=0.6)
        u += 0.6
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        self.play(FadeIn(g2), run_time=0.65)
        u += 0.65
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        o = g1.c2p(0, 0)
        arr = Arrow(o, g1.c2p(1.8, 1.2), color=YELLOW, buff=0, stroke_width=4)
        self.play(Create(arr), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        c1 = MathTex(r"[\mathbf{v}]_{\text{std}}", font_size=30).to_corner(UL).shift(DOWN * 0.8 + RIGHT * 0.3)
        c2 = MathTex(r"[\mathbf{v}]_{\mathcal{B}}", font_size=30, color=BLUE).next_to(c1, DOWN, buff=0.35)
        self.play(Write(c1), run_time=0.55)
        u += 0.55
        self.play(Write(c2), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        self.play(Indicate(arr, color=YELLOW), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        t1 = Text("New basis vectors expressed in old coordinates build the change matrix", font_size=22).shift(DOWN * 2.5)
        self.play(FadeIn(t1), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(t1), run_time=0.5)
        u += 0.5
        t2 = Text("The arrow stays fixed while the grid you read against moves", font_size=24).shift(DOWN * 2.5)
        self.play(Write(t2), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(t2), run_time=0.5)
        u += 0.5
        t3 = Text("Overlaying grids exposes that coordinates are viewer dependent", font_size=22).shift(DOWN * 2.5)
        self.play(FadeIn(t3), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(t3), run_time=0.5)
        u += 0.5
        t4 = Text("Switching basis simplifies many applied problems", font_size=26).shift(DOWN * 2.5)
        self.play(Write(t4), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(FadeOut(t4), FadeOut(c1), FadeOut(c2), FadeOut(arr), FadeOut(g2), FadeOut(g1), FadeOut(title), run_time=0.55)
        self.wait(0.5)
