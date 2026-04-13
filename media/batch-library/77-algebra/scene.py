from manim import *


class AbsoluteValueVScene(Scene):
    D = [9.03, 7.61, 7.27, 7.59, 7.54, 7.23, 6.17, 7.20, 8.55, 7.70]

    def construct(self):
        d = self.D
        title = Text("Absolute value graphs", font_size=38, color=BLUE)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(FadeOut(title), run_time=0.5)
        ax = Axes(
            x_range=[-3, 5, 1],
            y_range=[-0.5, 4, 1],
            x_length=8,
            y_length=4.5,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(LEFT * 0.2 + DOWN * 0.35)
        v0 = ax.plot(lambda x: abs(x), x_range=[-3, 3], color=YELLOW)
        lab = MathTex(r"y=|x|", font_size=32).to_corner(UR)
        self.play(Create(ax), Create(v0), Write(lab), run_time=1.5)
        self.wait(d[1] - 2.0)

        dot = Dot(ax.c2p(0, 0), color=RED)
        self.play(GrowFromCenter(dot), run_time=0.6)
        self.wait(d[2] - 0.6)

        self.play(FadeOut(dot), run_time=0.5)
        v1 = ax.plot(lambda x: abs(x - 2), x_range=[-1, 5], color=GREEN)
        lab2 = MathTex(r"y=|x-2|", font_size=30, color=GREEN).next_to(lab, DOWN, aligned_edge=RIGHT)
        self.play(Transform(v0, v1), FadeIn(lab2), run_time=1.25)
        self.wait(d[3] - 1.75)

        v2 = ax.plot(lambda x: 2 * abs(x - 2), x_range=[-0.5, 5], color=MAROON_B)
        lab3 = MathTex(r"y=2|x-2|", font_size=28, color=MAROON_B).next_to(lab2, DOWN, aligned_edge=RIGHT)
        self.play(Transform(v0, v2), FadeIn(lab3), run_time=1.25)
        self.wait(d[4] - 1.75)

        v3 = ax.plot(lambda x: 0.5 * abs(x - 2), x_range=[-2, 5], color=TEAL)
        lab3b = MathTex(r"y=\tfrac{1}{2}|x-2|", font_size=26, color=TEAL).move_to(lab3)
        self.play(Transform(v0, v3), ReplacementTransform(lab3, lab3b), run_time=1.0)
        self.wait(d[5] - 1.5)

        v4 = ax.plot(lambda x: 0.5 * abs(x - 2) + 1, x_range=[-2, 5], color=PURPLE_B)
        lab4 = MathTex(r"+k \text{ shifts up}", font_size=26).to_edge(DOWN, buff=0.4)
        self.play(Transform(v0, v4), FadeIn(lab4), run_time=1.0)
        self.wait(d[6] - 1.5)

        self.play(Indicate(VGroup(lab, lab2, lab3b), scale_factor=1.02), run_time=0.75)
        self.wait(d[7] - 0.75)

        hl = DashedLine(ax.c2p(-2, 1.5), ax.c2p(5, 1.5), color=GRAY)
        self.play(Create(hl), run_time=0.65)
        self.wait(d[8] - 0.65)

        self.play(FadeOut(hl), FadeOut(lab4), run_time=0.5)
        note = Text("V shape: shift, stretch, vertical move", font_size=26)
        note.to_edge(DOWN, buff=0.35)
        self.play(FadeIn(note), run_time=0.75)
        self.wait(d[9] - 1.25)

        self.play(
            FadeOut(note),
            FadeOut(lab3b),
            FadeOut(lab2),
            FadeOut(lab),
            FadeOut(v0),
            FadeOut(ax),
            run_time=0.5,
        )
        self.wait(0.5)
