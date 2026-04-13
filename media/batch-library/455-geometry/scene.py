from manim import *
import numpy as np


class GenScene455(Scene):
    def construct(self):
        D = [6.57, 7.0, 6.98, 7.17, 5.71, 5.97, 5.83, 6.14] * 8
        title = Text("Sphere Volume via Integration", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)

        r = 1.35
        ax = Line(LEFT * 2.0, RIGHT * 2.0, color=GRAY).shift(DOWN * 1.2)
        semi = Arc(radius=r, start_angle=0, angle=PI, arc_center=DOWN * 1.2, color=BLUE)
        cap = Text("Semicircle profile of radius r (rotate to get sphere)", font_size=22).move_to(UP * 2.05)
        body = VGroup(ax, semi, cap)
        rt = 1.05
        self.play(Create(ax), Create(semi), Write(cap), run_time=rt)
        self.wait(D[1] - rt)

        y0 = DOWN * 1.2 + UP * 0.45
        disk = Ellipse(width=2 * np.sqrt(max(r * r - 0.45 * 0.45, 0.01)), height=0.22, color=GREEN).move_to(y0)
        cap2 = Text("Slice at height y: disk radius sqrt(r squared minus y squared)", font_size=22).move_to(UP * 2.05)
        rt = 1.0
        self.play(FadeOut(cap), Create(disk), Write(cap2), run_time=rt)
        self.wait(D[2] - rt)

        intl = Text("V = integral from negative r to r of pi (r squared minus y squared) dy", font_size=22).move_to(ORIGIN + UP * 0.15)
        rt = 0.95
        self.play(FadeOut(semi), FadeOut(disk), FadeOut(ax), FadeOut(cap2), Write(intl), run_time=rt)
        self.wait(D[3] - rt)

        ev = Text("Antiderivative: pi (r squared y minus y cubed over three)", font_size=22).move_to(UP * 0.25)
        rt = 0.9
        self.play(FadeOut(intl), Write(ev), run_time=rt)
        self.wait(D[4] - rt)

        pl = Text("Plug y = r and y = -r, subtract", font_size=22).move_to(ORIGIN)
        rt = 0.85
        self.play(FadeOut(ev), Write(pl), run_time=rt)
        self.wait(D[5] - rt)

        res = Text("= four thirds pi r cubed", font_size=24, color=YELLOW).move_to(DOWN * 0.1)
        rt = 0.9
        self.play(FadeOut(pl), Write(res), run_time=rt)
        self.wait(D[6] - rt)

        prev = VGroup(title, res)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text("Stacking disks integrates pi (r squared minus y squared) dy into volume.", font_size=22)
        rt = 1.0
        self.play(FadeOut(prev), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
