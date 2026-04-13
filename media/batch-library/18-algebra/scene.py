from manim import *


class SystemsIntersectScene(Scene):
    D = [7.944, 4.44, 5.232, 5.904, 5.544, 5.928, 7.008, 5.64]

    def construct(self):
        d = self.D
        S = {str(i): 0.65 for i in range(7)}

        title = Text("Systems of equations", font_size=42, color=GOLD).to_edge(UP, buff=0.35)
        sub = Text(
            "Find coordinates that satisfy\nevery equation at once.",
            font_size=28,
            color=WHITE,
            line_spacing=1.1,
        ).next_to(title, DOWN, buff=0.35)
        self.play(Write(title), run_time=2.0)
        self.play(FadeIn(sub, shift=UP * 0.15), run_time=1.8)
        self.wait(d[0] - 3.8)
        self.play(FadeOut(title), FadeOut(sub), run_time=S["0"])

        axes = Axes(
            x_range=[-0.5, 5.5, 1],
            y_range=[-0.5, 5.5, 1],
            x_length=6.0,
            y_length=5.0,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(LEFT * 0.2)
        al = axes.get_axis_labels(x_label="x", y_label="y")
        self.play(Create(axes), Write(al), run_time=2.3)
        self.wait(d[1] - 2.3)
        self.wait(S["1"])

        line_a = axes.plot(lambda x: 0.8 * x + 0.4, x_range=[0, 4.5], color=BLUE, stroke_width=3)
        la = Text("First equation → line", font_size=26, color=BLUE).to_edge(DOWN, buff=0.3)
        self.play(Create(line_a), FadeIn(la, shift=UP * 0.1), run_time=2.0)
        self.wait(d[2] - 2.0)
        self.play(FadeOut(la), run_time=S["2"])

        line_b = axes.plot(lambda x: -0.8 * x + 3.6, x_range=[0, 4.5], color=RED, stroke_width=3)
        pt = Dot(axes.c2p(2, 2), color=YELLOW, radius=0.1)
        sol = MathTex(r"(2,\,2)", font_size=30, color=YELLOW).next_to(pt, UR, buff=0.15)
        self.play(Create(line_b), run_time=1.8)
        self.play(GrowFromCenter(pt), Write(sol), run_time=1.5)
        self.wait(d[3] - 3.3)
        self.play(FadeOut(sol), run_time=S["3"])

        cross = Text("Solution: both lines true here", font_size=26, color=GOLD).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(cross, shift=UP * 0.1), run_time=1.2)
        self.play(Indicate(pt, scale_factor=1.4), run_time=1.2)
        self.wait(d[4] - 2.4)
        self.play(FadeOut(cross), run_time=S["4"])

        self.play(FadeOut(line_a), FadeOut(line_b), FadeOut(pt), run_time=0.8)
        p1 = axes.plot(lambda x: x + 0.5, x_range=[0, 4], color=GREY_B, stroke_width=3)
        p2 = axes.plot(lambda x: x - 0.8, x_range=[0.8, 4.5], color=GREY_A, stroke_width=3)
        np_txt = Text("Parallel → no crossing → no solution", font_size=26, color=RED).to_edge(DOWN, buff=0.25)
        self.play(Create(p1), Create(p2), FadeIn(np_txt, shift=UP * 0.1), run_time=2.2)
        self.wait(d[5] - 2.2)
        self.play(FadeOut(np_txt), FadeOut(p1), FadeOut(p2), run_time=S["5"])

        same = axes.plot(lambda x: -0.5 * x + 3, x_range=[0, 5], color=GREEN, stroke_width=3)
        same2 = axes.plot(lambda x: -0.5 * x + 3, x_range=[0, 5], color=TEAL, stroke_width=2)
        inf_txt = Text("Same line → infinitely many solutions", font_size=26, color=GREEN).to_edge(DOWN, buff=0.25)
        self.play(Create(same), run_time=1.2)
        self.play(Create(same2), FadeIn(inf_txt, shift=UP * 0.1), run_time=1.8)
        self.wait(d[6] - 3.0)
        self.play(FadeOut(inf_txt), FadeOut(same), FadeOut(same2), run_time=S["6"])

        out = Text(
            "The intersection point solves the system.",
            font_size=30,
            color=GOLD,
        ).move_to(UP * 0.8)
        eqs = VGroup(
            MathTex(r"y = 0.8x + 0.4", font_size=28, color=BLUE),
            MathTex(r"y = -0.8x + 3.6", font_size=28, color=RED),
        ).arrange(DOWN, buff=0.35).next_to(out, DOWN, buff=0.5)
        self.play(Write(out), run_time=1.8)
        self.play(Write(eqs), run_time=1.8)
        self.wait(d[7] - 3.6 - 1.0)
        self.play(FadeOut(out), FadeOut(eqs), FadeOut(axes), FadeOut(al), run_time=1.0)
