from manim import *
import numpy as np


class GenScene456(Scene):
    def construct(self):
        D = [6.21, 6.33, 6.14, 6.04, 6.5, 6.12, 6.07, 6.33] * 8
        title = Text("Cylinder Surface Area by Unrolling", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)

        h, r = 1.6, 0.55
        body_rect = Rectangle(width=2 * r, height=h, color=BLUE).shift(LEFT * 1.2)
        top = Circle(radius=r, color=GREEN).next_to(body_rect, UP, buff=0)
        bot = Circle(radius=r, color=GREEN).next_to(body_rect, DOWN, buff=0)
        cap = Text("Side view: rectangle plus two circular caps", font_size=22).move_to(DOWN * 2.35)
        body = VGroup(body_rect, top, bot, cap)
        rt = 1.05
        self.play(Create(body_rect), Create(top), Create(bot), Write(cap), run_time=rt)
        self.wait(D[1] - rt)

        flat = Rectangle(width=2 * PI * r * 0.42, height=h, color=YELLOW).shift(RIGHT * 1.0)
        cap2 = Text("Unroll lateral surface: width becomes circumference", font_size=22).move_to(DOWN * 2.35)
        rt = 1.0
        self.play(FadeOut(body), Create(flat), Write(cap2), run_time=rt)
        self.wait(D[2] - rt)

        dim = VGroup(
            Text("Width = 2 pi r (scaled in picture)", font_size=22),
            Text("Height = h", font_size=22),
        ).arrange(DOWN, buff=0.35).move_to(UP * 0.2)
        rt = 0.95
        self.play(FadeOut(cap2), Write(dim), run_time=rt)
        self.wait(D[3] - rt)

        lat = Text("Lateral area = (2 pi r) times h = 2 pi r h", font_size=22).move_to(ORIGIN)
        rt = 0.9
        self.play(FadeOut(flat), FadeOut(dim), Write(lat), run_time=rt)
        self.wait(D[4] - rt)

        caps = Text("Two disks: 2 times pi r squared for top and bottom", font_size=22).move_to(UP * 0.15)
        rt = 0.9
        self.play(FadeOut(lat), Write(caps), run_time=rt)
        self.wait(D[5] - rt)

        tot = Text("Total SA = 2 pi r h + 2 pi r squared", font_size=24, color=GREEN).move_to(DOWN * 0.05)
        rt = 0.95
        self.play(FadeOut(caps), Write(tot), run_time=rt)
        self.wait(D[6] - rt)

        prev = VGroup(title, tot)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text("Unrolling the side gives a rectangle; add both circular bases for full area.", font_size=22)
        rt = 1.0
        self.play(FadeOut(prev), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
