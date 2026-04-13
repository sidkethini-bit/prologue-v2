from manim import *


class LinIndep137Scene(Scene):
    D = [6.41, 6.82, 5.76, 6.48, 6.51, 5.57, 6.87, 6.58, 7.20, 6.96]

    def construct(self):
        d = self.D
        u = 0.0
        title = Text("Independence: cannot build one vector from the others", font_size=28, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        plane = NumberPlane(x_range=[-1, 4], y_range=[-1, 3], faded_line_ratio=0.45).scale(0.6).shift(LEFT * 0.3 + DOWN * 0.2)
        self.play(Create(plane), run_time=0.6)
        u += 0.6
        o = plane.c2p(0, 0)
        a1 = Arrow(o, plane.c2p(2.0, 0.3), color=BLUE, buff=0, stroke_width=4)
        a2 = Arrow(o, plane.c2p(0.4, 1.8), color=TEAL, buff=0, stroke_width=4)
        self.play(Create(a1), run_time=0.55)
        u += 0.55
        self.play(Create(a2), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        pg = Polygon(o, a1.get_end(), a1.get_end() + (a2.get_end() - o), a2.get_end(), color=GREY_B, fill_opacity=0.2, stroke_width=2)
        self.play(Create(pg), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        a3 = Arrow(o, plane.c2p(2.2, 2.0), color=RED, buff=0, stroke_width=4)
        self.play(Create(a3), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        x = MathTex(r"c_1\mathbf{v}_1+c_2\mathbf{v}_2=\mathbf{v}_3\ ?", font_size=30).shift(DOWN * 2.45)
        self.play(Write(x), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        self.play(FadeOut(x), run_time=0.5)
        u += 0.5
        t1 = Text("No weights on the plane copy reach the red tip in general", font_size=22).shift(DOWN * 2.45)
        self.play(FadeIn(t1), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        self.play(FadeOut(t1), run_time=0.5)
        u += 0.5
        t2 = Text("Dependence would trap every vector inside the same span", font_size=24).shift(DOWN * 2.45)
        self.play(Write(t2), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(t2), run_time=0.5)
        u += 0.5
        t3 = Text("Independence means one direction genuinely leaves the parallelogram", font_size=22).shift(DOWN * 2.45)
        self.play(FadeIn(t3), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(t3), run_time=0.5)
        u += 0.5
        t4 = Text("Geometry: combination failure; algebra: only trivial null combination", font_size=20).shift(DOWN * 2.45)
        self.play(Write(t4), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(t4), run_time=0.5)
        u += 0.5
        t5 = MathTex(r"\sum c_i\mathbf{v}_i=\mathbf{0}\Rightarrow c_i=0", font_size=28).shift(DOWN * 2.45)
        self.play(FadeIn(t5), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(FadeOut(t5), FadeOut(a3), FadeOut(pg), FadeOut(a1), FadeOut(a2), FadeOut(plane), FadeOut(title), run_time=0.55)
        self.wait(0.5)
