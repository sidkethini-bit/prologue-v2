from manim import *
import numpy as np


class GenScene93(Scene):
    def construct(self):
        D = [6.96, 6.36, 7.75, 8.56, 9.67, 10.75, 6.91, 11.01] * 8
        i = 0
        title = Text("Surface Area of a Rectangular Prism", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        sx, sy = 0.5, 0.5
        base = [[-2 * sx, -1.5 * sy, 0], [2 * sx, -1.5 * sy, 0], [2 * sx, 1.5 * sy, 0], [-2 * sx, 1.5 * sy, 0]]
        off = np.array([0.6, 0.6, 0])
        top = [np.array(b) + off for b in base]
        prism = VGroup(
            Polygon(*base, color=BLUE, stroke_width=3),
            Polygon(*top, color=BLUE, stroke_width=3),
            *[Line(np.array(base[k]), top[k], color=BLUE, stroke_width=3) for k in range(4)],
        ).shift(DOWN * 0.3)
        ll = MathTex("l{=}4", font_size=24).next_to(prism, DOWN, buff=0.15)
        ww = MathTex("w{=}3", font_size=24).next_to(prism, RIGHT, buff=0.15)
        hh = MathTex("h{=}2", font_size=24).next_to(prism, LEFT, buff=0.15)
        cap = Text("Rectangular prism with l=4, w=3, h=2", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 1.0
        self.play(Create(prism), Write(ll), Write(ww), Write(hh), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        rw, rh_s = 0.5, 0.4
        W, H, L = 3, 2, 4
        center = Rectangle(width=L * rw, height=W * rh_s, color=GREEN, stroke_width=2).shift(DOWN * 0.2)
        top_r = Rectangle(width=L * rw, height=H * rh_s, color=YELLOW, stroke_width=2).next_to(center, UP, buff=0.04)
        bot_r = Rectangle(width=L * rw, height=H * rh_s, color=YELLOW, stroke_width=2).next_to(center, DOWN, buff=0.04)
        lft_r = Rectangle(width=W * rw, height=H * rh_s, color=ORANGE, stroke_width=2).next_to(center, LEFT, buff=0.04).align_to(center, UP)
        rgt_r = Rectangle(width=W * rw, height=H * rh_s, color=ORANGE, stroke_width=2).next_to(center, RIGHT, buff=0.04).align_to(center, UP)
        back_r = Rectangle(width=L * rw, height=W * rh_s, color=GREEN, stroke_width=2).next_to(bot_r, DOWN, buff=0.04)
        net = VGroup(center, top_r, bot_r, lft_r, rgt_r, back_r)
        lbl_ctr = Text("l×w", font_size=22).move_to(center)
        lbl_top = Text("l×h", font_size=22).move_to(top_r)
        lbl_bot = Text("l×h", font_size=22).move_to(bot_r)
        lbl_lft = Text("w×h", font_size=22).move_to(lft_r)
        lbl_rgt = Text("w×h", font_size=22).move_to(rgt_r)
        lbl_bk = Text("l×w", font_size=22).move_to(back_r)
        nlbls = VGroup(lbl_ctr, lbl_top, lbl_bot, lbl_lft, lbl_rgt, lbl_bk)
        cap2 = Text("Unfolded net: six rectangles (three pairs)", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 1.0
        self.play(FadeOut(VGroup(prism, ll, ww, hh, cap)), FadeIn(net), FadeIn(nlbls), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        pairs = Text("Two l×w faces, two l×h faces, two w×h faces", font_size=22).shift(UP * 2.2)
        rt = 0.8
        self.play(FadeOut(cap2), FadeIn(pairs), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        form = MathTex(r"SA = 2(lw + lh + wh)", font_size=28).shift(UP * 2.2)
        rt = 0.8
        self.play(FadeOut(pairs), Write(form), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        num = MathTex(r"SA = 2(12 + 8 + 6) = 2(26) = 52", font_size=26).shift(UP * 2.2)
        cap3 = Text("Substituting l=4, w=3, h=2", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.9
        self.play(FadeOut(form), Write(num), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        result = Text("Surface area = 52 square units", font_size=24, color=GREEN).shift(UP * 2.2)
        rt = 0.8
        self.play(FadeOut(num), FadeOut(cap3), FadeIn(result), run_time=rt)
        self.wait(D[i] - rt)
        i += 1

        self.play(FadeOut(VGroup(title, net, nlbls, result)), run_time=0.4)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text("A rectangular prism has SA = 2(lw + lh + wh).\nFor l=4, w=3, h=2: SA = 52 square units.", font_size=22).next_to(kt, DOWN, buff=0.3)
        rt = 1.0
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - 0.4 - rt)
        self.wait(5)
