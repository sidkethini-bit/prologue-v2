from manim import *


class Det129Scene(Scene):
    D = [7.01, 6.03, 7.54, 6.07, 6.75, 7.47, 6.65, 6.31, 6.31, 6.79]

    def construct(self):
        d = self.D
        M = np.array([[2.0, 1.0], [0.0, 2.0]])

        def mxy(x, y):
            w = M @ np.array([x, y])
            return float(w[0]), float(w[1])

        axes = Axes(x_range=[-0.5, 4.5, 1], y_range=[-0.5, 3.5, 1], x_length=7, y_length=5.2).shift(DOWN * 0.35)
        u = 0.0
        title = Text("Determinant scales area", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        self.play(Create(axes), run_time=0.6)
        u += 0.6
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        p00 = axes.c2p(0, 0)
        p10 = axes.c2p(1, 0)
        p11 = axes.c2p(1, 1)
        p01 = axes.c2p(0, 1)
        unit = Polygon(p00, p10, p11, p01, color=BLUE, fill_opacity=0.25, stroke_width=3)
        self.play(Create(unit), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        q00 = axes.c2p(*mxy(0, 0))
        q10 = axes.c2p(*mxy(1, 0))
        q11 = axes.c2p(*mxy(1, 1))
        q01 = axes.c2p(*mxy(0, 1))
        image = Polygon(q00, q10, q11, q01, color=TEAL, fill_opacity=0.35, stroke_width=3)
        self.play(Transform(unit, image), run_time=0.85)
        u += 0.85
        det = MathTex(r"\det=4", font_size=36, color=YELLOW).to_corner(UR).shift(LEFT * 0.2 + DOWN * 0.5)
        self.play(Write(det), run_time=0.5)
        u += 0.5
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        t1 = Text("Magnitude tells how much area grows or shrinks", font_size=26).shift(DOWN * 2.55)
        self.play(FadeIn(t1), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        self.play(FadeOut(t1), run_time=0.5)
        u += 0.5
        t2 = Text("Sign flips orientation while absolute value keeps the stretch", font_size=24).shift(DOWN * 2.55)
        self.play(Write(t2), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        self.play(FadeOut(t2), run_time=0.5)
        u += 0.5
        t3 = Text("Any region picks up the same area factor", font_size=26).shift(DOWN * 2.55)
        self.play(FadeIn(t3), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(t3), run_time=0.5)
        u += 0.5
        t4 = Text("Zero determinant collapses dimension so area dies", font_size=26).shift(DOWN * 2.55)
        self.play(Write(t4), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(t4), run_time=0.5)
        u += 0.5
        t5 = Text("The square deformation visualizes the numeric determinant", font_size=24).shift(DOWN * 2.55)
        self.play(FadeIn(t5), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(t5), run_time=0.5)
        u += 0.5
        t6 = MathTex(r"\text{area scale }=|\det A|", font_size=32).shift(DOWN * 2.55)
        self.play(Write(t6), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(FadeOut(t6), FadeOut(det), FadeOut(unit), FadeOut(axes), FadeOut(title), run_time=0.55)
        self.wait(0.5)
