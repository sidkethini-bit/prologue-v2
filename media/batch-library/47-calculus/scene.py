from manim import *
import numpy as np


class SecantToTangentScene(Scene):
    D = [5.064, 6.72, 5.448, 4.8, 6.216, 6.696, 5.28, 6.984]

    def construct(self):
        d = self.D
        sil = 0.55

        def f(x):
            return 0.22 * x**2 + 0.6

        def fp(x):
            return 0.44 * x

        # seg 0
        title = Text("Secant to tangent", font_size=44, color=GOLD).to_edge(UP, buff=0.35)
        sub = Text("How the derivative appears on the graph", font_size=26, color=WHITE)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(sub, shift=UP * 0.12), run_time=1.2)
        self.wait(max(0.05, d[0] - 2.4))
        self.play(FadeOut(title), FadeOut(sub), run_time=sil)

        # seg 1
        axes = Axes(
            x_range=[0, 4.5, 1],
            y_range=[0, 5, 1],
            x_length=6.0,
            y_length=3.8,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.25)
        al = axes.get_axis_labels(x_label="x", y_label="y")
        graph = axes.plot(f, x_range=[0.15, 4.2], color=BLUE, stroke_width=3)
        gl = MathTex(r"y = f(x)", font_size=30, color=BLUE).next_to(axes, UP, buff=0.1)
        self.play(Create(axes), Write(al), run_time=1.2)
        self.play(Create(graph), Write(gl), run_time=1.3)
        self.wait(max(0.05, d[1] - 2.5))
        self.play(FadeOut(gl), run_time=sil)

        # seg 2
        a, b = 1.2, 3.0
        d1 = Dot(axes.c2p(a, f(a)), color=YELLOW, radius=0.09)
        d2 = Dot(axes.c2p(b, f(b)), color=YELLOW, radius=0.09)
        sec = Line(axes.c2p(a, f(a)), axes.c2p(b, f(b)), color=YELLOW, stroke_width=3)
        cap = Text("Secant through two points", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(d1), FadeIn(d2), run_time=1.0)
        self.play(Create(sec), Write(cap), run_time=1.2)
        self.wait(max(0.05, d[2] - 2.2))
        self.play(FadeOut(cap), run_time=sil)

        # seg 3
        cap2 = Text("Slide the right point leftward…", font_size=24, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap2), run_time=1.0)
        bs = [2.5, 2.1, 1.8, 1.5, 1.35]
        for nb in bs:
            new_p = axes.c2p(nb, f(nb))
            new_sec = Line(axes.c2p(a, f(a)), new_p, color=YELLOW, stroke_width=3)
            self.play(
                d2.animate.move_to(new_p),
                Transform(sec, new_sec),
                run_time=0.55,
            )
        self.wait(max(0.05, d[3] - 1.0 - len(bs) * 0.55))
        self.play(FadeOut(cap2), run_time=sil)

        # seg 4
        cap3 = Text("The secant pivots; slope stabilizes", font_size=24, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap3), run_time=1.0)
        bs2 = [1.28, 1.24, 1.22]
        for nb in bs2:
            new_p = axes.c2p(nb, f(nb))
            new_sec = Line(axes.c2p(a, f(a)), new_p, color=YELLOW, stroke_width=3)
            self.play(
                d2.animate.move_to(new_p),
                Transform(sec, new_sec),
                run_time=0.45,
            )
        self.wait(max(0.05, d[4] - 1.0 - len(bs2) * 0.45))
        self.play(FadeOut(cap3), run_time=sil)

        # seg 5
        self.play(FadeOut(d2), run_time=0.3)
        tang_x = np.linspace(0.2, 4.0, 80)
        ta = 1.2
        slope = fp(ta)
        inter = f(ta) - slope * ta
        tang_pts = [axes.c2p(x, slope * x + inter) for x in tang_x]
        tangent = VMobject(color=GREEN, stroke_width=3)
        tangent.set_points_as_corners(tang_pts)
        cap4 = Text("Limit: tangent line at the point", font_size=24, color=GREEN).to_edge(DOWN, buff=0.35)
        self.play(ReplacementTransform(sec, tangent), Write(cap4), run_time=1.4)
        self.wait(max(0.05, d[5] - 1.7))
        self.play(FadeOut(cap4), run_time=sil)

        # seg 6
        form = MathTex(r"f'(a)", r"\text{ = slope of tangent at }", r"a", font_size=34, color=GOLD)
        form.to_edge(UP, buff=0.4)
        self.play(Write(form), run_time=1.6)
        self.wait(max(0.05, d[6] - 1.6))
        self.play(FadeOut(form), run_time=sil)

        # seg 7
        fin = Text(
            "Derivative = instant slope = secant → tangent",
            font_size=28,
            color=GOLD,
            line_spacing=1.05,
        ).move_to(UP * 0.2)
        self.play(Write(fin), run_time=1.5)
        self.wait(max(0.05, d[7] - 1.5))
        self.play(
            FadeOut(fin),
            FadeOut(axes),
            FadeOut(al),
            FadeOut(graph),
            FadeOut(tangent),
            FadeOut(d1),
            run_time=0.8,
        )
