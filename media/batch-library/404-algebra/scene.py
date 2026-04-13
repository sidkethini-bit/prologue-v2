from manim import *


class ComplexRootsScene(Scene):
    D = [7.62, 7.17, 7.4, 6.57, 7.77, 7.62, 6.35, 5.6, 7.1, 6.42]

    def construct(self):
        d = self.D
        fs = 32

        t0 = Text("Negative discriminant → complex roots", font_size=fs + 2)
        self.play(Write(t0), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(FadeOut(t0), run_time=0.55)
        eq = MathTex(r"x^2 + 4x + 5 = 0", font_size=fs + 6)
        abc = MathTex(r"a=1,\ b=4,\ c=5", font_size=fs).next_to(eq, DOWN, buff=0.45)
        self.play(Write(eq), run_time=0.65)
        self.play(FadeIn(abc), run_time=0.55)
        self.wait(d[1] - 0.65 - 0.55 - 0.55)

        self.play(FadeOut(abc), run_time=0.55)
        disc = MathTex(r"b^2 - 4ac = 16 - 20 = -4", font_size=fs + 2).next_to(eq, DOWN, buff=0.5)
        self.play(Write(disc), run_time=0.75)
        self.wait(d[2] - 0.75 - 0.55)

        self.play(eq.animate.to_edge(UP).scale(0.85), FadeOut(disc), run_time=0.65)
        plane = Axes(
            x_range=[-4, 2, 1],
            y_range=[-2, 2, 1],
            x_length=6,
            y_length=4,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.35)
        rl = Text("Real part", font_size=22).next_to(plane.x_axis, DOWN, buff=0.15)
        self.play(Create(plane), FadeIn(rl), run_time=0.75)
        re = MathTex(r"\mathrm{Re} = -\frac{b}{2a} = -2", font_size=28).to_corner(UL)
        self.play(Write(re), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.75 - 0.65)

        self.play(FadeOut(rl), run_time=0.55)
        im = MathTex(r"\mathrm{Im} = \pm\frac{\sqrt{4}}{2a} = \pm i", font_size=28).next_to(re, DOWN, aligned_edge=LEFT)
        self.play(Write(im), run_time=0.75)
        self.wait(d[4] - 0.75 - 0.55)

        self.play(FadeOut(re), FadeOut(im), run_time=0.55)
        z1 = Dot(plane.c2p(-2, 1), color=YELLOW, radius=0.12)
        z2 = Dot(plane.c2p(-2, -1), color=YELLOW, radius=0.12)
        h_line = DashedLine(plane.c2p(-3.5, 0), plane.c2p(1.5, 0), color=GRAY_B)
        self.play(Create(h_line), run_time=0.55)
        self.play(GrowFromCenter(z1), GrowFromCenter(z2), run_time=0.65)
        self.wait(d[5] - 0.55 - 0.65 - 0.55)

        br = Brace(VGroup(z1, z2), direction=RIGHT, color=BLUE)
        blab = Text("conjugate pair", font_size=24).next_to(br, RIGHT, buff=0.15)
        self.play(Create(br), FadeIn(blab), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.55)

        self.play(FadeOut(br), FadeOut(blab), run_time=0.55)
        para = plane.plot(lambda x: x**2 + 4 * x + 5, x_range=[-3.2, 0.8], color=GREEN)
        self.play(Create(para), run_time=0.75)
        note = Text("No x-intercepts", font_size=26, color=RED).to_edge(DOWN)
        self.play(FadeIn(note), run_time=0.55)
        self.wait(d[7] - 0.75 - 0.55 - 0.55)

        self.play(FadeOut(note), run_time=0.55)
        alg = Text("Algebra: √ of negative discriminant → imaginary", font_size=26)
        alg.to_edge(DOWN)
        self.play(Write(alg), run_time=0.75)
        self.wait(d[8] - 0.75 - 0.55)

        self.play(FadeOut(alg), FadeOut(para), FadeOut(h_line), run_time=0.55)
        fin = Text("Complex plane shows both roots symmetrically", font_size=28)
        self.play(Write(fin), run_time=0.75)
        self.wait(d[9] - 0.75 - 0.55)

        self.play(
            FadeOut(fin), FadeOut(z1), FadeOut(z2), FadeOut(plane), FadeOut(eq), run_time=0.55
        )
        self.wait(0.5)
