from manim import *


class IntegrationByParts118Scene(Scene):
    D = [7.23, 6.72, 6.94, 7.56, 7.54, 6.65, 6.65, 7.78, 7.54, 6.89]

    def construct(self):
        d = self.D
        title = Text("Integration by parts", font_size=40, weight=BOLD).to_edge(UP)

        rect = Rectangle(width=5, height=2.6, color=WHITE, stroke_width=3).move_to(ORIGIN + UP * 0.1)
        diag = Line(rect.get_corner(UL), rect.get_corner(DR), color=YELLOW, stroke_width=2)

        p1 = Polygon(rect.get_corner(UL), rect.get_corner(UR), rect.get_corner(DR), color=BLUE, fill_opacity=0.35, stroke_width=2)
        p2 = Polygon(rect.get_corner(UL), rect.get_corner(DL), rect.get_corner(DR), color=RED, fill_opacity=0.35, stroke_width=2)

        form = MathTex(r"\int u\,dv = uv - \int v\,du", font_size=34).to_edge(DOWN, buff=0.55)
        lab_u = MathTex(r"u", font_size=32, color=BLUE).next_to(rect, LEFT, buff=0.15)
        lab_v = MathTex(r"v", font_size=32, color=RED).next_to(rect, DOWN, buff=0.15)

        self.play(Write(title), run_time=0.5)
        self.play(Create(rect), run_time=0.5)
        self.wait(max(0, d[0] - 1.0))

        self.play(Write(lab_u), Write(lab_v), run_time=0.5)
        self.play(Write(form), run_time=0.5)
        self.wait(max(0, d[1] - 1.0))

        self.play(Create(diag), run_time=0.5)
        self.play(FadeIn(p1), FadeIn(p2), run_time=0.5)
        self.wait(max(0, d[2] - 1.0))

        self.play(Indicate(p1, scale_factor=1.02), run_time=0.5)
        self.play(Indicate(p2, scale_factor=1.02), run_time=0.5)
        self.wait(max(0, d[3] - 1.0))

        self.play(p1.animate.shift(LEFT * 0.08), p2.animate.shift(RIGHT * 0.08), run_time=0.5)
        self.play(p1.animate.shift(RIGHT * 0.08), p2.animate.shift(LEFT * 0.08), run_time=0.5)
        self.wait(max(0, d[4] - 1.0))

        self.play(Indicate(form[0][0:5], scale_factor=1.05), run_time=0.5)
        self.play(Indicate(form[0][6:15], scale_factor=1.05), run_time=0.5)
        self.wait(max(0, d[5] - 1.0))

        tip = Text("Choose u to simplify after differentiation", font_size=26).next_to(form, UP, buff=0.25)
        self.play(Write(tip), run_time=0.5)
        self.wait(max(0, d[6] - 0.5))

        self.play(FadeOut(tip), run_time=0.5)
        ex = Text("log and inverse trig are common u picks", font_size=26).next_to(form, UP, buff=0.25)
        self.play(Write(ex), run_time=0.5)
        self.wait(max(0, d[7] - 1.0))

        book = Text("Area bookkeeping, not magic", font_size=28, color=GREEN).next_to(form, UP, buff=0.25)
        self.play(ReplacementTransform(ex, book), run_time=0.5)
        self.wait(max(0, d[8] - 0.5))

        self.wait(max(0, d[9] - 2.0))
        self.play(
            FadeOut(VGroup(title, rect, diag, p1, p2, form, lab_u, lab_v, book)),
            run_time=0.5,
        )
        self.wait(0.5)
