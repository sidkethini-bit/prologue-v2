from manim import *


class TrigIdentitiesAlgebraScene(Scene):
    D = [6.87, 8.62, 8.04, 8.55, 6.65, 7.03, 8.67, 6.65, 9.12, 6.53]

    def construct(self):
        d = self.D

        t0 = Text("Trig identities from the unit circle", font_size=40, color=BLUE)
        self.play(Write(t0), run_time=0.95)
        self.wait(d[0] - 0.95)

        self.play(t0.animate.scale(0.55).to_edge(UP), run_time=0.55)
        axes = Axes(
            x_range=[-1.4, 1.4, 1],
            y_range=[-1.4, 1.4, 1],
            x_length=5.2,
            y_length=5.2,
            axis_config={"include_tip": True, "font_size": 22},
        ).shift(DOWN * 0.15)
        o = axes.c2p(0, 0)
        r = np.linalg.norm(axes.c2p(1, 0) - o)
        circ = Circle(radius=r, color=BLUE_C, stroke_width=3).move_to(o)
        theta = PI / 4
        px, py = np.cos(theta), np.sin(theta)
        p = axes.c2p(px, py)
        dot_p = Dot(p, color=YELLOW, radius=0.1)
        h_line = DashedLine(axes.c2p(px, 0), p, color=TEAL, stroke_width=2)
        v_line = DashedLine(axes.c2p(0, py), p, color=ORANGE, stroke_width=2)
        xl = MathTex(r"\cos\theta", font_size=32, color=TEAL).next_to(h_line, DOWN, buff=0.12)
        yl = MathTex(r"\sin\theta", font_size=32, color=ORANGE).next_to(v_line, LEFT, buff=0.12)
        self.play(Create(axes), Create(circ), run_time=1.05)
        self.play(FadeIn(dot_p), Create(h_line), Create(v_line), FadeIn(xl), FadeIn(yl), run_time=0.95)
        self.wait(d[1] - 0.55 - 1.05 - 0.95)

        xy = MathTex(r"x^2+y^2=1", font_size=40, color=WHITE).to_edge(DOWN, buff=0.5)
        self.play(Write(xy), run_time=0.85)
        self.wait(d[2] - 0.85)

        self.play(FadeOut(xy), run_time=0.5)
        id1 = MathTex(r"\cos^2\theta+\sin^2\theta=1", font_size=38, color=GREEN)
        id1.to_edge(DOWN, buff=0.45)
        box1 = SurroundingRectangle(id1, color=GREEN, buff=0.14)
        self.play(Write(id1), Create(box1), run_time=1.05)
        self.wait(d[3] - 1.05 - 0.5)

        note = Text("Pythagorean identity — by substitution", font_size=28, color=YELLOW)
        note.next_to(id1, UP, buff=0.35)
        self.play(FadeIn(note), run_time=0.65)
        self.wait(d[4] - 0.65)

        self.play(FadeOut(note), FadeOut(box1), FadeOut(id1), run_time=0.5)
        tan_def = MathTex(r"\tan\theta=\frac{\sin\theta}{\cos\theta}", font_size=40, color=GOLD)
        tan_def.to_edge(DOWN, buff=0.5)
        self.play(Write(tan_def), run_time=0.95)
        self.wait(d[5] - 0.95 - 0.5)

        self.play(FadeOut(tan_def), run_time=0.5)
        step = MathTex(
            r"= \frac{\sin\theta}{\cos\theta}\cdot\frac{1/\cos\theta}{1/\cos\theta}",
            font_size=34,
        )
        step.to_edge(DOWN, buff=0.48)
        self.play(Write(step), run_time=1.05)
        self.wait(d[6] - 1.05 - 0.5)

        self.play(FadeOut(step), run_time=0.5)
        prod = MathTex(r"=\sin\theta\cdot\sec\theta", font_size=40, color=MAROON_B)
        prod.to_edge(DOWN, buff=0.5)
        self.play(Write(prod), run_time=0.95)
        self.wait(d[7] - 0.95 - 0.5)

        self.play(FadeOut(prod), run_time=0.5)
        div_step = MathTex(
            r"\frac{\cos^2\theta+\sin^2\theta}{\cos^2\theta}=\frac{1}{\cos^2\theta}",
            font_size=32,
        ).to_edge(DOWN, buff=0.45)
        self.play(Write(div_step), run_time=1.1)
        self.wait(d[8] - 1.1 - 0.5)

        self.play(FadeOut(div_step), run_time=0.5)
        sec_id = MathTex(r"1+\tan^2\theta=\sec^2\theta", font_size=40, color=PURPLE_B)
        sec_id.to_edge(DOWN, buff=0.48)
        self.play(Write(sec_id), run_time=0.95)
        self.wait(d[9] - 0.95 - 0.5)

        self.play(
            FadeOut(sec_id),
            FadeOut(t0),
            FadeOut(axes),
            FadeOut(circ),
            FadeOut(dot_p),
            FadeOut(h_line),
            FadeOut(v_line),
            FadeOut(xl),
            FadeOut(yl),
            run_time=0.5,
        )
        self.wait(0.5)
