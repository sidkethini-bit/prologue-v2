from manim import *
import math


class HalfAngleScene(Scene):
    D = [7.65, 7.57, 6.67, 6.83, 6.75, 6.15, 7.65, 8.25, 7.72, 7.12]

    def construct(self):
        d = self.D
        th = 1.12
        th2 = th / 2
        R = 2.35
        C = LEFT * 2.75 + DOWN * 0.1

        title = Text("Half-angle formulas", font_size=40, color=BLUE)
        self.play(Write(title), run_time=0.5)
        self.wait(d[0] - 0.5)

        self.play(title.animate.scale(0.42).to_edge(UP), run_time=0.5)
        circ = Circle(radius=R, color=WHITE, stroke_width=2.5).move_to(C)
        self.play(Create(circ), run_time=0.5)
        self.wait(d[1] - 1.0)

        xax = Line(C, C + R * RIGHT, color=GRAY_A)
        p_full = C + R * (math.cos(th) * RIGHT + math.sin(th) * UP)
        ray = Line(C, p_full, color=YELLOW, stroke_width=3)
        arc_big = Arc(radius=0.52, start_angle=0, angle=th, arc_center=C, color=ORANGE, stroke_width=3)
        self.play(Create(xax), run_time=0.5)
        self.play(Create(ray), run_time=0.5)
        self.play(Create(arc_big), run_time=0.5)
        self.wait(d[2] - 1.5)

        p_half = C + R * (math.cos(th2) * RIGHT + math.sin(th2) * UP)
        ray_half = Line(C, p_half, color=GREEN, stroke_width=3)
        arc_half = Arc(radius=0.38, start_angle=0, angle=th2, arc_center=C, color=TEAL, stroke_width=3)
        self.play(Create(ray_half), run_time=0.5)
        self.play(Create(arc_half), run_time=0.5)
        self.wait(d[3] - 1.0)

        dot = Dot(p_half, radius=0.08, color=RED)
        base = C + R * math.cos(th2) * RIGHT
        v_seg = DashedLine(base, p_half, color=RED, stroke_width=2)
        self.play(FadeIn(dot), Create(v_seg), run_time=0.5)
        self.play(Indicate(v_seg, scale_factor=1.05), run_time=0.5)
        self.wait(d[4] - 1.0)

        h_seg = DashedLine(C, base, color=GREEN, stroke_width=2)
        self.play(Create(h_seg), run_time=0.5)
        self.play(Indicate(h_seg, scale_factor=1.05), run_time=0.5)
        self.wait(d[5] - 1.0)

        eq_geo = MathTex(r"\cos\theta = 1 - 2\sin^2\frac{\theta}{2}", font_size=30).to_edge(RIGHT).shift(UP * 1.0)
        self.play(Write(eq_geo), run_time=0.5)
        self.wait(d[6] - 0.5)

        self.play(FadeOut(eq_geo), run_time=0.5)
        eq_s = MathTex(
            r"\sin\frac{\theta}{2} = \pm\sqrt{\frac{1-\cos\theta}{2}}",
            font_size=28,
        ).to_edge(RIGHT).shift(UP * 0.6)
        self.play(Write(eq_s), run_time=0.5)
        self.wait(d[7] - 0.5)

        self.play(FadeOut(eq_s), run_time=0.5)
        eq_c = MathTex(
            r"\cos\frac{\theta}{2} = \pm\sqrt{\frac{1+\cos\theta}{2}}",
            font_size=28,
        ).to_edge(RIGHT).shift(UP * 0.6)
        self.play(Write(eq_c), run_time=0.5)
        self.wait(d[8] - 1.0)

        self.play(FadeOut(eq_c), run_time=0.5)
        sign_note = Text("Pick \u00b1 from the quadrant of \u03b8/2", font_size=26).to_edge(DOWN)
        self.play(FadeIn(sign_note), run_time=0.5)
        self.wait(d[9] - 1.5)
        self.play(
            FadeOut(title),
            FadeOut(circ),
            FadeOut(xax),
            FadeOut(ray),
            FadeOut(ray_half),
            FadeOut(arc_big),
            FadeOut(arc_half),
            FadeOut(dot),
            FadeOut(v_seg),
            FadeOut(h_seg),
            FadeOut(sign_note),
            run_time=0.5,
        )
        self.wait(0.5)
