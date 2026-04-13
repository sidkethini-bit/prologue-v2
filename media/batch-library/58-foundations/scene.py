from manim import *


class CardinalityPairingScene(Scene):
    D = [4.62, 4.92, 5.15, 5.75, 4.33, 5.98, 4.62, 6.42, 5.9, 5.67]

    def construct(self):
        d = self.D

        # seg 0
        title = Text("Finite versus infinite", font_size=44, color=BLUE)
        title.to_edge(UP, buff=0.4)
        self.play(Write(title), run_time=1.3)
        self.wait(d[0] - 1.3)

        # seg 1
        fin = Text("Finite: the list eventually ends", font_size=32, color=WHITE)
        fin.next_to(title, DOWN, buff=0.5)
        self.play(Write(fin), run_time=1.4)
        self.wait(d[1] - 1.4)
        self.play(FadeOut(fin), run_time=0.4)

        # seg 2 — three labeled dots, count stops at three
        dots = VGroup(*[Dot(radius=0.14, color=YELLOW) for _ in range(3)])
        dots.arrange(RIGHT, buff=0.85).move_to(DOWN * 0.25)
        labs = VGroup(
            MathTex(r"P_1", font_size=30),
            MathTex(r"P_2", font_size=30),
            MathTex(r"P_3", font_size=30),
        )
        for i in range(3):
            labs[i].next_to(dots[i], DOWN, buff=0.22)
        self.play(LaggedStart(*[FadeIn(dt, scale=0.5) for dt in dots], lag_ratio=0.4), run_time=1.15)
        self.play(Write(labs), run_time=1.05)
        self.wait(d[2] - 2.2)

        # seg 3 — infinite ellipsis row
        inf_row = VGroup()
        for i in range(5):
            inf_row.add(Dot(radius=0.11, color=TEAL).shift(RIGHT * i * 0.55))
        inf_row.add(MathTex(r"\cdots", font_size=36, color=WHITE).shift(RIGHT * 5 * 0.55 + RIGHT * 0.35))
        inf_row.move_to(DOWN * 0.35)
        self.play(
            FadeOut(dots),
            FadeOut(labs),
            FadeIn(inf_row, shift=UP * 0.15),
            run_time=1.0,
        )
        self.wait(d[3] - 1.0)

        # seg 4
        self.play(FadeOut(inf_row), run_time=0.45)
        card = MathTex(r"|A|", r"\text{ = size of }", r"A", font_size=38)
        card[0].set_color(GOLD)
        card[2].set_color(YELLOW)
        card.move_to(ORIGIN)
        self.play(Write(card), run_time=1.8)
        self.wait(d[4] - 1.8)
        self.play(FadeOut(card), run_time=0.4)

        # seg 5 — pairing two sets of three
        left_dots = VGroup(*[Dot(LEFT * 2.2 + DOWN * 0.4 + UP * i * 0.75, color=BLUE) for i in range(-1, 2)])
        right_dots = VGroup(*[Dot(RIGHT * 2.2 + DOWN * 0.4 + UP * i * 0.75, color=GREEN) for i in range(-1, 2)])
        pairs = VGroup()
        for i in range(3):
            pairs.add(Line(left_dots[i].get_center(), right_dots[i].get_center(), color=GREY_A, stroke_width=2))
        self.play(LaggedStart(*[FadeIn(x) for x in left_dots], lag_ratio=0.3), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(x) for x in right_dots], lag_ratio=0.3), run_time=1.0)
        self.play(LaggedStart(*[Create(p) for p in pairs], lag_ratio=0.25), run_time=1.2)
        self.wait(d[5] - 3.2)
        self.play(FadeOut(left_dots), FadeOut(right_dots), FadeOut(pairs), run_time=0.45)

        # seg 6
        pair_txt = Text("Pairing: one partner each, none left over", font_size=28, color=WHITE)
        pair_txt.move_to(ORIGIN)
        self.play(Write(pair_txt), run_time=1.6)
        self.wait(d[6] - 1.6)
        self.play(FadeOut(pair_txt), run_time=0.4)

        # seg 7 — naturals sketch
        nums = VGroup(*[MathTex(str(n), font_size=28, color=ORANGE) for n in range(1, 5)])
        nums.arrange(RIGHT, buff=0.55).move_to(UP * 0.35)
        ell = MathTex(r"\ldots", font_size=36).next_to(nums, RIGHT, buff=0.25)
        cap = Text("countably infinite template", font_size=26, color=GREY_A)
        cap.to_edge(DOWN, buff=0.55)
        self.play(Write(nums), run_time=1.2)
        self.play(Write(ell), run_time=0.8)
        self.play(FadeIn(cap), run_time=0.95)
        self.wait(d[7] - 2.95)
        self.play(FadeOut(nums), FadeOut(ell), FadeOut(cap), run_time=0.45)

        # seg 8
        fin_inf = Text("Finite size is a number; infinite is not a single counting number", font_size=26, color=GOLD)
        fin_inf.move_to(ORIGIN)
        self.play(Write(fin_inf), run_time=2.2)
        self.wait(d[8] - 2.2)
        self.play(FadeOut(fin_inf), run_time=0.45)

        # seg 9
        mini_l = Dot(LEFT * 1.5 + DOWN * 0.2, color=BLUE)
        mini_r = Dot(RIGHT * 1.5 + DOWN * 0.2, color=GREEN)
        mini_ln = Line(mini_l, mini_r, color=YELLOW, stroke_width=3)
        diag_txt = Text("Match elements to compare sizes", font_size=30, color=TEAL)
        diag_txt.to_edge(UP, buff=0.85)
        self.play(FadeOut(title), run_time=0.35)
        self.play(Write(diag_txt), run_time=1.1)
        self.play(FadeIn(mini_l), FadeIn(mini_r), Create(mini_ln), run_time=1.0)
        self.wait(d[9] - 2.1)
        self.play(FadeOut(diag_txt), FadeOut(mini_l), FadeOut(mini_r), FadeOut(mini_ln), run_time=0.45)

        self.wait(0.5)
