from manim import *


class ComplexMultiply215Scene(Scene):
    D = [8.64, 8.26, 8.23, 8.04, 9.05, 9.65, 8.50, 9.10, 9.05, 8.57]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[-0.5, 3, 1],
            y_range=[-0.5, 3, 1],
            x_length=5.0,
            y_length=5.0,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.15 + LEFT * 0.2)

        title = Text("Complex multiply: Argand plane", font_size=34, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.58).to_edge(UP), Create(axes), run_time=0.65)
        lbl = MathTex(r"\text{Re}\quad\ \text{Im}", font_size=26).to_corner(UL, buff=0.35)
        self.play(FadeIn(lbl), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65 - 0.65)

        self.play(FadeOut(lbl), run_time=0.5)
        z1 = axes.c2p(1.8, 0.7)
        z2 = axes.c2p(1.2, 1.4)
        a1 = Arrow(axes.c2p(0, 0), z1, buff=0, color=BLUE)
        a2 = Arrow(axes.c2p(0, 0), z2, buff=0, color=GREEN)
        self.play(GrowFromCenter(a1), GrowFromCenter(a2), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.5)

        self.play(FadeOut(a1), FadeOut(a2), run_time=0.5)
        ai = Arrow(axes.c2p(0, 0), axes.c2p(0, 1.5), buff=0, color=YELLOW)
        imark = MathTex("i:\ 90^\circ", font_size=28, color=YELLOW).shift(UP * 0.55 + LEFT * 2.8)
        self.play(GrowFromCenter(ai), Write(imark), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.65)

        self.play(FadeOut(ai), FadeOut(imark), run_time=0.5)
        rs = MathTex(r"\times\, r\in\mathbb{R}:\ \text{scale only}", font_size=28).shift(UP * 1.05)
        self.play(Write(rs), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.5)

        self.play(FadeOut(rs), run_time=0.5)
        a1 = Arrow(axes.c2p(0, 0), z1, buff=0, color=BLUE)
        a2 = Arrow(axes.c2p(0, 0), z2, buff=0, color=GREEN)
        self.play(GrowFromCenter(a1), GrowFromCenter(a2), run_time=0.65)
        geo = Text("Angles add, lengths multiply", font_size=28).shift(UP * 1.1)
        self.play(FadeIn(geo), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(geo), run_time=0.5)
        alg = Text("Multiplication = rotation + scaling together", font_size=26).shift(UP * 1.05)
        self.play(Write(alg), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(alg), FadeOut(a1), FadeOut(a2), run_time=0.5)
        unit = MathTex(r"|z|=1 \Rightarrow \text{rotation on unit circle}", font_size=28).shift(UP * 1.05)
        self.play(Write(unit), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(unit), run_time=0.5)
        pol = Text("Polar form exposes multiply = add angles", font_size=26).shift(UP * 1.05)
        self.play(FadeIn(pol), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(pol), run_time=0.5)
        fin = Text("Draw vectors from the origin to see the product", font_size=26).shift(UP * 1.0)
        self.play(Write(fin), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(FadeOut(fin), FadeOut(axes), FadeOut(title), run_time=0.5)
        self.wait(0.5)
