from manim import *


class SumDiffRotation107Scene(Scene):
    D = [6.91, 7.03, 7.08, 6.99, 7.61, 8.76, 7.06, 8.07, 7.75, 6.72]

    def construct(self):
        d = self.D
        ax = Axes(
            x_range=[-1.4, 1.4, 0.5],
            y_range=[-1.4, 1.4, 0.5],
            x_length=5,
            y_length=5,
            axis_config={"include_tip": True, "font_size": 22},
        ).shift(LEFT * 0.2 + DOWN * 0.2)
        circ = Circle(radius=2.0, color=GRAY_B, stroke_width=2).move_to(ax.c2p(0, 0))
        O = ax.c2p(0, 0)
        alpha, beta = 0.55, 0.45
        Pa = ax.c2p(np.cos(alpha), np.sin(alpha))
        Pb = ax.c2p(np.cos(alpha + beta), np.sin(alpha + beta))
        r_a = Line(O, Pa, color=BLUE, stroke_width=3)
        r_ab = Line(O, Pb, color=RED, stroke_width=3)
        arc_a = Arc(radius=0.45, start_angle=0, angle=alpha, arc_center=O, color=BLUE)
        arc_b = Arc(radius=0.38, start_angle=alpha, angle=beta, arc_center=O, color=RED)
        la = MathTex(r"\alpha", font_size=28, color=BLUE).next_to(arc_a, RIGHT, buff=0.05)
        lb = MathTex(r"\beta", font_size=28, color=RED).next_to(arc_b, UP, buff=0.05)

        t0 = Text("Sum formulas from composed rotations", font_size=34, weight=BOLD).to_edge(UP)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.5).to_edge(UP), Create(ax), Create(circ), run_time=0.65)
        self.wait(d[1] - 0.5 - 0.65)

        self.play(Create(r_a), run_time=0.65)
        dot_a = Dot(Pa, color=BLUE, radius=0.07)
        self.play(GrowFromCenter(dot_a), run_time=0.5)
        self.wait(d[2] - 0.65 - 0.5)

        self.play(Create(r_ab), run_time=0.65)
        dot_b = Dot(Pb, color=RED, radius=0.07)
        self.play(GrowFromCenter(dot_b), run_time=0.5)
        self.wait(d[3] - 0.65 - 0.5)

        self.play(Create(arc_a), Create(arc_b), Write(la), Write(lb), run_time=0.65)
        self.wait(d[4] - 0.65)

        fcos = MathTex(
            r"\cos(\alpha+\beta)=\cos\alpha\cos\beta-\sin\alpha\sin\beta",
            font_size=28,
        ).to_edge(DOWN)
        self.play(Write(fcos), run_time=0.65)
        self.wait(d[5] - 0.65)

        fsin = MathTex(
            r"\sin(\alpha+\beta)=\sin\alpha\cos\beta+\cos\alpha\sin\beta",
            font_size=28,
        ).to_edge(DOWN)
        self.play(ReplacementTransform(fcos, fsin), run_time=0.65)
        self.wait(d[6] - 0.65)

        fdif = MathTex(
            r"\sin(\alpha-\beta)=\sin\alpha\cos\beta-\cos\alpha\sin\beta",
            font_size=28,
        ).to_edge(DOWN)
        self.play(ReplacementTransform(fsin, fdif), run_time=0.65)
        self.wait(d[7] - 0.65)

        self.play(Indicate(r_ab, scale_factor=1.05), run_time=0.65)
        self.wait(d[8] - 0.65)

        fin = Text("Rotation composition = sum and difference identities", font_size=28, color=GREEN).move_to(ORIGIN + UP * 0.3)
        self.play(
            FadeOut(t0, ax, circ, r_a, r_ab, dot_a, dot_b, arc_a, arc_b, la, lb, fdif),
            FadeIn(fin),
            run_time=0.65,
        )
        self.wait(d[9] - 0.65 - 1.0)
        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
