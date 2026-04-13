from manim import *


class PythagoreanUnitCircle101Scene(Scene):
    D = [7.61, 7.18, 7.92, 8.67, 6.39, 7.11, 7.18, 8.26, 6.82, 7.08]

    def construct(self):
        d = self.D
        plane = Axes(
            x_range=[-1.8, 1.8, 0.5],
            y_range=[-1.8, 1.8, 0.5],
            x_length=6,
            y_length=6,
            axis_config={"include_numbers": True, "font_size": 22},
        )
        circ = Circle(radius=2, color=YELLOW, stroke_width=3).move_to(plane.c2p(0, 0))
        O = plane.c2p(0, 0)
        ang = 0.75 * PI
        P = plane.c2p(np.cos(ang), np.sin(ang))
        rad = Line(O, P, color=WHITE, stroke_width=3)
        dot = Dot(P, color=RED, radius=0.08)
        hx = DashedLine(P, plane.c2p(np.cos(ang), 0), color=BLUE, stroke_width=2)
        vy = DashedLine(P, plane.c2p(0, np.sin(ang)), color=GREEN, stroke_width=2)

        t0 = Text("Pythagorean identities from the unit circle", font_size=34, weight=BOLD).to_edge(UP)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.48).to_edge(UP), run_time=0.5)
        self.play(FadeIn(plane), Create(circ), run_time=0.65)
        self.wait(d[1] - 0.5 - 0.65)

        self.play(Create(rad), GrowFromCenter(dot), run_time=0.65)
        self.play(Create(hx), Create(vy), run_time=0.65)
        self.wait(d[2] - 0.65 * 2)

        cx = MathTex(r"\cos\theta", font_size=30, color=BLUE).next_to(plane.c2p(np.cos(ang) / 2, 0), DOWN, buff=0.15)
        sy = MathTex(r"\sin\theta", font_size=30, color=GREEN).next_to(plane.c2p(0, np.sin(ang) / 2), LEFT, buff=0.12)
        self.play(Write(cx), Write(sy), run_time=0.65)
        self.wait(d[3] - 0.65)

        id1 = MathTex(r"\cos^2\theta+\sin^2\theta=1", font_size=36).to_edge(DOWN)
        self.play(Write(id1), run_time=0.65)
        self.wait(d[4] - 0.65)

        self.play(Indicate(circ, scale_factor=1.03), run_time=0.65)
        self.wait(d[5] - 0.65)

        id2 = MathTex(r"1+\tan^2\theta=\sec^2\theta", font_size=32).to_edge(DOWN)
        self.play(ReplacementTransform(id1, id2), run_time=0.65)
        self.wait(d[6] - 0.65)

        id3 = MathTex(r"\cot^2\theta+1=\csc^2\theta", font_size=32).to_edge(DOWN)
        self.play(ReplacementTransform(id2, id3), run_time=0.65)
        self.wait(d[7] - 0.65)

        self.play(FadeOut(id3), run_time=0.5)
        note = Text("Same right triangle, different ratio names", font_size=28).to_edge(DOWN)
        self.play(FadeIn(note), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        fin = Text("Projections on the axes encode every Pythagorean trig identity", font_size=28, color=GOLD).move_to(ORIGIN + DOWN * 0.2)
        self.play(
            FadeOut(t0, plane, circ, rad, dot, hx, vy, cx, sy, note),
            FadeIn(fin),
            run_time=0.65,
        )
        self.wait(d[9] - 0.65 - 1.0)
        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
