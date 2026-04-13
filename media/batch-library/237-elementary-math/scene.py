from manim import *


class Money237Scene(Scene):
    D = [5.9, 5.45, 5.0, 5.38, 5.15, 5.3, 5.38, 5.45, 5.45, 6.95]

    def construct(self):
        d = self.D

        t0 = Text("Money Math", font_size=46, color=GREEN)
        self.play(Write(t0), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(FadeOut(t0), run_time=0.5)
        q = Circle(radius=0.38, color="#A8A8A8", fill_opacity=0.35, stroke_width=3)
        q_txt = Text("25¢", font_size=26, color=WHITE).move_to(q.get_center())
        di = Circle(radius=0.32, color=GRAY_B, fill_opacity=0.4, stroke_width=2).shift(RIGHT * 1.8)
        di_txt = Text("10¢", font_size=24, color=WHITE).move_to(di.get_center())
        ni = Circle(radius=0.3, color=GRAY, fill_opacity=0.45, stroke_width=2).shift(RIGHT * 3.4)
        ni_txt = Text("5¢", font_size=24, color=WHITE).move_to(ni.get_center())
        self.play(FadeIn(VGroup(q, q_txt)), run_time=0.65)
        self.play(FadeIn(VGroup(di, di_txt)), run_time=0.65)
        self.play(FadeIn(VGroup(ni, ni_txt)), run_time=0.65)
        self.wait(d[1] - 0.65 * 3 - 0.5)

        self.play(FadeOut(q), FadeOut(di), FadeOut(ni), FadeOut(q_txt), FadeOut(di_txt), FadeOut(ni_txt), run_time=0.5)
        pe = Circle(radius=0.26, color="#CD7F32", fill_opacity=0.7, stroke_width=2)
        pe_txt = Text("1¢", font_size=26, color=WHITE).move_to(pe.get_center())
        self.play(FadeIn(pe), FadeIn(pe_txt), run_time=0.85)
        self.wait(d[2] - 0.85 - 0.5)

        self.play(FadeOut(pe), FadeOut(pe_txt), run_time=0.5)
        q1 = Circle(radius=0.34, color="#A8A8A8", fill_opacity=0.35, stroke_width=2)
        q2 = Circle(radius=0.34, color="#A8A8A8", fill_opacity=0.35, stroke_width=2).next_to(q1, RIGHT, buff=0.15)
        d1 = Circle(radius=0.3, color=GRAY_B, fill_opacity=0.4, stroke_width=2).next_to(q2, RIGHT, buff=0.35)
        grp = VGroup(q1, q2, d1).move_to(ORIGIN + UP * 0.2)
        amt = Text("50¢ + 10¢ = 60¢", font_size=34, color=YELLOW).next_to(grp, DOWN, buff=0.45)
        self.play(FadeIn(grp), run_time=0.85)
        self.play(Write(amt), run_time=0.85)
        self.wait(d[3] - 0.85 - 0.85 - 0.5)

        self.play(FadeOut(grp), FadeOut(amt), run_time=0.5)
        dimes = VGroup(*[Circle(radius=0.22, color=GRAY_B, fill_opacity=0.45).shift(RIGHT * (i * 0.48 - 2.2)) for i in range(10)])
        bill = Rectangle(width=1.8, height=0.85, color=GREEN, fill_opacity=0.65, stroke_width=2)
        bill_txt = Text("$1", font_size=36, color=WHITE).move_to(bill.get_center())
        bill_group = VGroup(bill, bill_txt).next_to(dimes, DOWN, buff=0.55)
        self.play(FadeIn(dimes), run_time=0.85)
        self.play(FadeIn(bill_group), run_time=0.85)
        self.wait(d[4] - 0.85 - 0.85 - 0.5)

        self.play(FadeOut(dimes), FadeOut(bill_group), run_time=0.5)
        b2 = Rectangle(width=2.0, height=0.9, color=TEAL, fill_opacity=0.55, stroke_width=2)
        t_b = Text("$1", font_size=34, color=WHITE).move_to(b2.get_center() + LEFT * 0.35)
        qq1 = Circle(radius=0.28, color="#A8A8A8", fill_opacity=0.35).next_to(b2, RIGHT, buff=0.35)
        qq2 = qq1.copy().next_to(qq1, RIGHT, buff=0.12)
        cap = Text("$1.50", font_size=38, color=GOLD).next_to(VGroup(b2, qq1, qq2), DOWN, buff=0.45)
        self.play(FadeIn(b2), FadeIn(t_b), run_time=0.65)
        self.play(FadeIn(qq1), FadeIn(qq2), run_time=0.65)
        self.play(Write(cap), run_time=0.75)
        self.wait(d[5] - 0.65 - 0.65 - 0.75 - 0.5)

        self.play(FadeOut(b2), FadeOut(t_b), FadeOut(qq1), FadeOut(qq2), FadeOut(cap), run_time=0.5)
        rg = Text("Regroup small coins → bigger value", font_size=30, color=BLUE_B)
        self.play(Write(rg), run_time=1.0)
        self.wait(d[6] - 1.0 - 0.5)

        self.play(FadeOut(rg), run_time=0.5)
        tr = Text("10 pennies trade for 1 dime", font_size=32, color=PINK)
        self.play(FadeIn(tr), run_time=0.85)
        self.wait(d[7] - 0.85 - 0.5)

        self.play(FadeOut(tr), run_time=0.5)
        ct = Text("Count biggest coins first!", font_size=34, color=ORANGE)
        self.play(Write(ct), run_time=1.0)
        self.wait(d[8] - 1.0 - 0.5)

        self.play(FadeOut(ct), run_time=0.5)
        pr = Text("Practice makes paying easy!", font_size=32, color=PURPLE)
        self.play(FadeIn(pr), run_time=0.85)
        self.wait(d[9] - 0.85 - 0.5)

        self.play(FadeOut(pr), run_time=0.5)
        self.wait(0.5)
