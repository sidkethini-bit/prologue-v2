from manim import *
import numpy as np


class GenScene92(Scene):
    def construct(self):
        D = [6.52, 5.8, 6.14, 7.48, 6.5, 6.33, 7.03, 8.52] * 8
        title = Text("Arc length and sector area", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)
        Cc = LEFT * 3.2 + UP * 0.1
        Rm = 1.25
        circ = Circle(radius=Rm, color=BLUE).move_to(Cc)
        rad = Line(Cc, Cc + Rm * RIGHT, color=YELLOW)
        lr = MathTex(r"r = 6", font_size=28).next_to(rad, UP, buff=0.12)
        left_g = VGroup(circ, rad, lr)
        rt = 1.0
        self.play(Create(circ), Create(rad), Write(lr), run_time=rt)
        self.wait(D[1] - rt)
        sec = Sector(
            radius=Rm,
            start_angle=0,
            angle=np.radians(60),
            arc_center=Cc,
            color=GREEN,
            fill_opacity=0.35,
            stroke_width=2,
        )
        e2 = MathTex(r"\theta = 60^\circ", font_size=26).move_to(RIGHT * 3.3 + UP * 2.2)
        rt = 1.0
        self.play(FadeIn(sec), Write(e2), run_time=rt)
        self.wait(D[2] - rt)
        fL = MathTex(r"L = \frac{\theta}{360^\circ}\cdot 2\pi r", font_size=28).move_to(RIGHT * 3.3 + UP * 1.0)
        rt = 1.0
        self.play(FadeOut(e2), Write(fL), run_time=rt)
        self.wait(D[3] - rt)
        fA = MathTex(r"A = \frac{\theta}{360^\circ}\cdot \pi r^2", font_size=28).move_to(RIGHT * 3.3 + UP * 1.0)
        rt = 1.0
        self.play(FadeOut(fL), Write(fA), run_time=rt)
        self.wait(D[4] - rt)
        numL = MathTex(
            r"L = \frac{60}{360}\cdot 2\pi(6) = 2\pi",
            font_size=26,
        ).move_to(RIGHT * 3.3 + UP * 0.2)
        rt = 1.0
        self.play(FadeOut(fA), Write(numL), run_time=rt)
        self.wait(D[5] - rt)
        numA = MathTex(
            r"A = \frac{60}{360}\cdot \pi(6^2) = 6\pi",
            font_size=26,
        ).move_to(RIGHT * 3.3 + UP * 0.2)
        rt = 1.0
        self.play(FadeOut(numL), Write(numA), run_time=rt)
        self.wait(D[6] - rt)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text(
            "Arc length and sector area scale with the fraction theta over three-sixty;\nfor r equals six and sixty degrees, L equals two pi and A equals six pi.",
            font_size=22,
        )
        rt = 1.0
        self.play(FadeOut(VGroup(left_g, sec, numA)), FadeOut(title), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
