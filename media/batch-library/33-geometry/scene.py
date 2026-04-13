from manim import *
import numpy as np


class GenScene33(Scene):
    def construct(self):
        D = [7.46, 5.47, 9.21, 8.47, 11.35, 9.5, 8.56, 7.82] * 8
        i = 0
        title = Text("Distance Formula", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        ax = Axes(x_range=[0, 6, 1], y_range=[0, 6, 1], x_length=4.5, y_length=4.5,
                  axis_config={"include_tip": True, "font_size": 20}).shift(LEFT * 1.5 + DOWN * 0.2)
        xl = Text("x", font_size=22).next_to(ax.x_axis.get_end(), DOWN, 0.1)
        yl = Text("y", font_size=22).next_to(ax.y_axis.get_end(), LEFT, 0.1)
        Ap = ax.c2p(1, 1)
        Bp = ax.c2p(4, 5)
        dA = Dot(Ap, color=YELLOW, radius=0.08)
        dB = Dot(Bp, color=YELLOW, radius=0.08)
        tA = MathTex(r"A(1,1)", font_size=22).next_to(Ap, DL, 0.12)
        tB = MathTex(r"B(4,5)", font_size=22).next_to(Bp, UR, 0.12)
        cap = Text("Plot points A and B", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 1.2
        self.play(Create(ax), Write(xl), Write(yl), FadeIn(dA), FadeIn(dB),
                  Write(tA), Write(tB), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        Hp = ax.c2p(4, 1)
        hseg = DashedLine(Ap, Hp, color=GREEN, stroke_width=3)
        vseg = DashedLine(Hp, Bp, color=GREEN, stroke_width=3)
        hyp = Line(Ap, Bp, color=ORANGE, stroke_width=3)
        cap2 = Text("Form a right triangle with the axes", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 1.0
        self.play(FadeOut(cap), Create(hseg), Create(vseg), Create(hyp), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        lx = MathTex(r"\Delta x = 3", font_size=24, color=GREEN).next_to(hseg, DOWN, buff=0.15)
        ly = MathTex(r"\Delta y = 4", font_size=24, color=GREEN).next_to(vseg, RIGHT, buff=0.15)
        cap3 = Text("Horizontal leg = 3, vertical leg = 4", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.9
        self.play(FadeOut(cap2), Write(lx), Write(ly), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        dist = MathTex(r"d = \sqrt{3^2 + 4^2} = \sqrt{25} = 5", font_size=26, color=ORANGE)
        dist.next_to(ax, RIGHT, buff=0.4).shift(UP * 0.3)
        cap4 = Text("Apply the Pythagorean theorem", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.9
        self.play(FadeOut(cap3), Write(dist), FadeIn(cap4), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        form = MathTex(r"d = \sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}", font_size=26)
        form.next_to(dist, DOWN, buff=0.4)
        cap5 = Text("General distance formula", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.9
        self.play(FadeOut(cap4), Write(form), FadeIn(cap5), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        recap = Text("The distance is the hypotenuse of the right triangle\nformed by the coordinate differences.", font_size=22)
        recap.next_to(ax, RIGHT, buff=0.4).shift(UP * 0.3)
        rt = 0.9
        self.play(FadeOut(VGroup(dist, form, cap5)), FadeIn(recap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        self.play(FadeOut(VGroup(title, ax, xl, yl, dA, dB, tA, tB, hseg, vseg, hyp, lx, ly, recap)), run_time=0.4)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text("Distance = hypotenuse of a right triangle\nwith legs from coordinate differences.", font_size=22).next_to(kt, DOWN, buff=0.3)
        rt = 1.0
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - 0.4 - rt)
        self.wait(5)
