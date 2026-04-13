from manim import *


class Cross138Scene(Scene):
    D = [6.67, 5.62, 6.19, 6.48, 6.65, 6.29, 6.99, 6.94, 5.79, 6.70]

    def construct(self):
        d = self.D
        u = 0.0
        title = Text("Cross product: perpendicular vector and parallelogram area", font_size=26, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        axes = Axes(x_range=[-0.5, 3.5, 1], y_range=[-0.5, 3.5, 1], x_length=6, y_length=5).shift(DOWN * 0.2)
        self.play(Create(axes), run_time=0.6)
        u += 0.6
        o = axes.c2p(0, 0)
        a = Arrow(o, axes.c2p(2.2, 0.4), color=BLUE, buff=0, stroke_width=4)
        b = Arrow(o, axes.c2p(0.8, 2.2), color=RED, buff=0, stroke_width=4)
        self.play(Create(a), run_time=0.55)
        u += 0.55
        self.play(Create(b), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        pg = Polygon(o, a.get_end(), a.get_end() + (b.get_end() - o), b.get_end(), color=TEAL, fill_opacity=0.25, stroke_width=2)
        self.play(Create(pg), run_time=0.6)
        u += 0.6
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        cp = Arrow(o, axes.c2p(0.3, 2.9), color=YELLOW, buff=0, stroke_width=4)
        self.play(Create(cp), run_time=0.55)
        u += 0.55
        lab = MathTex(r"\mathbf{a}\times\mathbf{b}", font_size=30, color=YELLOW).next_to(cp.get_end(), RIGHT, buff=0.1)
        self.play(Write(lab), run_time=0.5)
        u += 0.5
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        self.play(FadeOut(lab), run_time=0.5)
        u += 0.5
        f = MathTex(r"\|\mathbf{a}\times\mathbf{b}\|=\|\mathbf{a}\|\|\mathbf{b}\|\sin\theta", font_size=26).shift(DOWN * 2.55)
        self.play(Write(f), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        self.play(FadeOut(f), run_time=0.5)
        u += 0.5
        det = MathTex(r"\mathbf{a}\times\mathbf{b}=\det\begin{bmatrix}\hat{i}&\hat{j}&\hat{k}\\ a_1&a_2&a_3\\ b_1&b_2&b_3\end{bmatrix}", font_size=22).shift(DOWN * 2.55)
        self.play(FadeIn(det), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        self.play(FadeOut(det), run_time=0.5)
        u += 0.5
        rh = Text("Right-hand rule picks between the two perpendicular directions", font_size=22).shift(DOWN * 2.55)
        self.play(Write(rh), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(rh), run_time=0.5)
        u += 0.5
        ar = Text("Doubling a side doubles the parallelogram area", font_size=26).shift(DOWN * 2.55)
        self.play(FadeIn(ar), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(ar), run_time=0.5)
        u += 0.5
        ap = Text("Parallelogram area matches cross product length", font_size=26).shift(DOWN * 2.55)
        self.play(Write(ap), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(ap), run_time=0.5)
        u += 0.5
        us = Text("Torque and surface normals reuse this perpendicular area story", font_size=22).shift(DOWN * 2.55)
        self.play(FadeIn(us), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(FadeOut(us), FadeOut(cp), FadeOut(pg), FadeOut(a), FadeOut(b), FadeOut(axes), FadeOut(title), run_time=0.55)
        self.wait(0.5)
