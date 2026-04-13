from manim import *


class Span140Scene(Scene):
    D = [5.98, 6.12, 6.36, 5.79, 6.55, 5.88, 7.11, 6.87, 6.72, 5.88]

    def construct(self):
        d = self.D
        u = 0.0
        title = Text("Span of two vectors fills the plane", font_size=34, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3], faded_line_ratio=0.45).scale(0.55).shift(DOWN * 0.25)
        self.play(Create(plane), run_time=0.6)
        u += 0.6
        o = plane.c2p(0, 0)
        v1 = Arrow(o, plane.c2p(1.8, 0.4), color=BLUE, buff=0, stroke_width=4)
        v2 = Arrow(o, plane.c2p(0.5, 1.6), color=RED, buff=0, stroke_width=4)
        self.play(Create(v1), run_time=0.55)
        u += 0.55
        self.play(Create(v2), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        combos = VGroup()
        for s in [-1.2, -0.6, 0.0, 0.6, 1.2]:
            for t in [-1.2, -0.6, 0.0, 0.6, 1.2]:
                tip = plane.c2p(1.8 * s + 0.5 * t, 0.4 * s + 1.6 * t)
                combos.add(Dot(tip, radius=0.04, color=YELLOW, fill_opacity=0.55))
        self.play(FadeIn(combos), run_time=0.65)
        u += 0.65
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        pg = Polygon(o, v1.get_end(), v1.get_end() + (v2.get_end() - o), v2.get_end(), color=TEAL, fill_opacity=0.15, stroke_width=2)
        self.play(Create(pg), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        t1 = Text("Every point in the plane is some a v1 plus b v2 when independent", font_size=20).shift(DOWN * 2.55)
        self.play(Write(t1), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        self.play(FadeOut(t1), run_time=0.5)
        u += 0.5
        t2 = Text("Parallel vectors would span only a line, not the whole plane", font_size=24).shift(DOWN * 2.55)
        self.play(FadeIn(t2), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        self.play(FadeOut(t2), run_time=0.5)
        u += 0.5
        t3 = Text("Two independent directions give two free coefficients", font_size=26).shift(DOWN * 2.55)
        self.play(Write(t3), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(t3), run_time=0.5)
        u += 0.5
        t4 = Text("Many combinations at once visualize coverage, not one answer", font_size=22).shift(DOWN * 2.55)
        self.play(FadeIn(t4), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(t4), run_time=0.5)
        u += 0.5
        t5 = MathTex(r"\mathrm{Span}\{\mathbf{v}_1,\mathbf{v}_2\}=\{a\mathbf{v}_1+b\mathbf{v}_2\}", font_size=26).shift(DOWN * 2.55)
        self.play(Write(t5), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(t5), run_time=0.5)
        u += 0.5
        t6 = Text("Independent pairs paint the entire plane through mixing", font_size=26).shift(DOWN * 2.55)
        self.play(FadeIn(t6), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(FadeOut(t6), FadeOut(combos), FadeOut(pg), FadeOut(v1), FadeOut(v2), FadeOut(plane), FadeOut(title), run_time=0.55)
        self.wait(0.5)
