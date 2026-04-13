from manim import *


class TabularIntegrationByPartsScene(Scene):
    D = [7.66, 6.39, 7.44, 6.34, 6.99, 6.67, 6.51, 7.23, 6.89, 6.86]
    SIL = {str(i): 0.65 for i in range(9)}

    def seg_done(self, i, d, elapsed, *to_fade):
        sil = self.SIL.get(str(i))
        fade_rt = 0.55 if sil is None else 0.65
        if sil is None:
            if to_fade:
                self.wait(max(0.0, d[i] - elapsed - fade_rt))
                self.play(FadeOut(VGroup(*to_fade)), run_time=fade_rt)
            else:
                self.wait(max(0.0, d[i] - elapsed))
        else:
            self.wait(max(0.0, d[i] - elapsed - fade_rt))
            if to_fade:
                self.play(FadeOut(VGroup(*to_fade)), run_time=fade_rt)
            else:
                self.wait(fade_rt)

    def construct(self):
        d = self.D

        e = 0.0
        title = Text("Integration by parts — tabular layout", font_size=34, color=GOLD).to_edge(UP, buff=0.28)
        self.play(Write(title), run_time=0.85)
        e += 0.85
        self.seg_done(0, d, e, title)

        e = 0.0
        ex = MathTex(r"\int u\, dv", font_size=40, color=BLUE).move_to(UP * 1.9)
        self.play(Write(ex), run_time=0.8)
        e += 0.8
        hint = Text("Choose u to differentiate and dv to integrate", font_size=26, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(hint), run_time=0.85)
        e += 0.85
        self.seg_done(1, d, e, ex, hint)

        e = 0.0
        hD = Text("D", font_size=36, color=YELLOW).move_to(LEFT * 2.8 + UP * 0.9)
        hI = Text("I", font_size=36, color=TEAL).move_to(RIGHT * 0.2 + UP * 0.9)
        line = Line(LEFT * 4 + UP * 0.55, RIGHT * 3.5 + UP * 0.55, color=GRAY)
        self.play(Write(hD), Write(hI), Create(line), run_time=0.95)
        e += 0.95
        r0d = MathTex(r"x^2", font_size=36, color=WHITE).move_to(LEFT * 2.8 + DOWN * 0.05)
        r0i = MathTex(r"e^x", font_size=36, color=WHITE).move_to(RIGHT * 0.2 + DOWN * 0.05)
        self.play(Write(r0d), Write(r0i), run_time=0.9)
        e += 0.9
        self.seg_done(2, d, e)

        e = 0.0
        r1d = MathTex(r"2x", font_size=34, color=WHITE).move_to(LEFT * 2.8 + DOWN * 0.85)
        r1i = MathTex(r"e^x", font_size=34, color=WHITE).move_to(RIGHT * 0.2 + DOWN * 0.85)
        self.play(Write(r1d), Write(r1i), run_time=0.95)
        e += 0.95
        cap = Text("Derivatives down, antiderivatives down", font_size=24, color=WHITE).to_edge(DOWN, buff=0.32)
        self.play(Write(cap), run_time=0.8)
        e += 0.8
        self.seg_done(3, d, e, cap)

        e = 0.0
        r2d = MathTex(r"2", font_size=34, color=WHITE).move_to(LEFT * 2.8 + DOWN * 1.65)
        r2i = MathTex(r"e^x", font_size=34, color=WHITE).move_to(RIGHT * 0.2 + DOWN * 1.65)
        self.play(Write(r2d), Write(r2i), run_time=0.9)
        e += 0.9
        s0 = Text("+", font_size=40, color=GREEN).move_to(LEFT * 4.5 + DOWN * 0.05)
        s1 = Text("−", font_size=44, color=RED).move_to(LEFT * 4.5 + DOWN * 0.85)
        s2 = Text("+", font_size=40, color=GREEN).move_to(LEFT * 4.5 + DOWN * 1.65)
        self.play(FadeIn(s0), FadeIn(s1), FadeIn(s2), run_time=0.85)
        e += 0.85
        self.seg_done(4, d, e, s0, s1, s2)

        e = 0.0
        diag = DashedLine(r0d.get_right() + RIGHT * 0.15, r1i.get_left() + LEFT * 0.1, color=YELLOW)
        diag2 = DashedLine(r1d.get_right() + RIGHT * 0.15, r2i.get_left() + LEFT * 0.1, color=YELLOW)
        self.play(Create(diag), Create(diag2), run_time=0.85)
        e += 0.85
        pair = Text("Multiply along diagonals with these signs", font_size=24, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(pair), run_time=0.8)
        e += 0.8
        self.seg_done(5, d, e, diag, diag2, pair)

        e = 0.0
        r3d = MathTex(r"0", font_size=34, color=GRAY).move_to(LEFT * 2.8 + DOWN * 2.45)
        r3i = MathTex(r"e^x", font_size=34, color=WHITE).move_to(RIGHT * 0.2 + DOWN * 2.45)
        self.play(Write(r3d), Write(r3i), run_time=0.85)
        e += 0.85
        tail = Text("Stop when derivatives hit zero", font_size=26, color=TEAL).move_to(UP * 2.35)
        self.play(Write(tail), run_time=0.8)
        e += 0.8
        self.seg_done(6, d, e, tail)

        e = 0.0
        rem = MathTex(r"- \int 0\cdot e^x\,dx", font_size=30, color=GRAY).move_to(DOWN * 2.55)
        self.play(Write(rem), run_time=0.9)
        e += 0.9
        self.seg_done(7, d, e, rem)

        e = 0.0
        book = Text("Table tracks signs so you never drop a term", font_size=26, color=GOLD).move_to(UP * 2.2)
        self.play(Write(book), run_time=0.85)
        e += 0.85
        self.seg_done(8, d, e, book)

        e = 0.0
        fin = Text("D column and I column: alternating signs, diagonal products.", font_size=24, color=WHITE).move_to(DOWN * 0.2)
        self.play(FadeIn(fin), run_time=0.9)
        e += 0.9
        self.play(Indicate(VGroup(hD, hI), scale_factor=1.08), run_time=0.8)
        e += 0.8
        self.seg_done(9, d, e, fin)
        self.wait(0.5)
