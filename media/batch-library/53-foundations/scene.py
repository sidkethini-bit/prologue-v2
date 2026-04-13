from manim import *


class ArithmeticSequencesScene(Scene):
    D = [5.45, 4.33, 5.15, 5.3, 4.7, 5.15, 5.08, 4.55, 5.3, 5.08]

    def construct(self):
        d = self.D

        # seg 0
        title = Text("Arithmetic sequences", font_size=44, color=BLUE)
        title.to_edge(UP, buff=0.4)
        sub = Text("Add the same amount each time", font_size=30, color=WHITE)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(Write(title), run_time=1.4)
        self.play(FadeIn(sub, shift=UP * 0.12), run_time=1.3)
        self.wait(d[0] - 2.7)
        self.play(FadeOut(sub), run_time=0.45)

        # seg 1
        d_lbl = MathTex(r"d", font_size=56, color=YELLOW)
        d_lbl.next_to(title, DOWN, buff=0.5)
        d_txt = Text("common difference", font_size=28, color=YELLOW)
        d_txt.next_to(d_lbl, DOWN, buff=0.25)
        self.play(Write(d_lbl), run_time=1.1)
        self.play(FadeIn(d_txt), run_time=1.0)
        self.wait(d[1] - 2.1)
        self.play(FadeOut(d_lbl), FadeOut(d_txt), run_time=0.45)

        # seg 2 — first term 3
        t3 = MathTex(r"3", font_size=48, color=WHITE).move_to(LEFT * 3 + DOWN * 0.2)
        self.play(Write(t3), run_time=1.3)
        self.wait(d[2] - 1.3)

        # seg 3 — grow chain
        gap = 1.35
        t5 = MathTex(r"5", font_size=48, color=WHITE).move_to(LEFT * 3 + gap + DOWN * 0.2)
        t7 = MathTex(r"7", font_size=48, color=WHITE).move_to(LEFT * 3 + 2 * gap + DOWN * 0.2)
        t9 = MathTex(r"9", font_size=48, color=WHITE).move_to(LEFT * 3 + 3 * gap + DOWN * 0.2)
        a1 = Arrow(t3.get_right(), t5.get_left(), buff=0.12, color=GREEN, stroke_width=4)
        a2 = Arrow(t5.get_right(), t7.get_left(), buff=0.12, color=GREEN, stroke_width=4)
        a3 = Arrow(t7.get_right(), t9.get_left(), buff=0.12, color=GREEN, stroke_width=4)
        p1 = MathTex(r"+2", font_size=28, color=GREEN).next_to(a1, UP, buff=0.08)
        p2 = MathTex(r"+2", font_size=28, color=GREEN).next_to(a2, UP, buff=0.08)
        p3 = MathTex(r"+2", font_size=28, color=GREEN).next_to(a3, UP, buff=0.08)
        self.play(Create(a1), Write(p1), Write(t5), run_time=1.1)
        self.play(Create(a2), Write(p2), Write(t7), run_time=1.1)
        self.play(Create(a3), Write(p3), Write(t9), run_time=1.1)
        self.wait(d[3] - 3.3)

        # seg 4 — highlight d
        d_eq = MathTex(r"d = 2", font_size=40, color=YELLOW).to_edge(DOWN, buff=0.55)
        self.play(Write(d_eq), run_time=1.0)
        self.play(Indicate(VGroup(p1, p2, p3), scale_factor=1.2), run_time=1.0)
        self.wait(d[4] - 2.0)
        self.play(
            FadeOut(d_eq),
            FadeOut(title),
            FadeOut(t3),
            FadeOut(t5),
            FadeOut(t7),
            FadeOut(t9),
            FadeOut(a1),
            FadeOut(a2),
            FadeOut(a3),
            FadeOut(p1),
            FadeOut(p2),
            FadeOut(p3),
            run_time=0.55,
        )

        # seg 5
        form = MathTex(r"a_n", r"=", r"a_1", r"+", r"(n-1)", r"d", font_size=40)
        form[0].set_color(BLUE)
        form[2].set_color(ORANGE)
        form[5].set_color(YELLOW)
        form.move_to(UP * 0.35)
        self.play(Write(form), run_time=2.4)
        self.wait(d[5] - 2.4)
        self.play(FadeOut(form), run_time=0.45)

        # seg 6
        line = Line(LEFT * 2.2, RIGHT * 2.2, color=BLUE).move_to(DOWN * 0.35)
        b_up = Brace(line, direction=UP, color=BLUE)
        b_lab = Text("n minus 1 jumps", font_size=28, color=BLUE)
        b_lab.next_to(b_up, UP, buff=0.1)
        first = MathTex(r"a_1", font_size=36, color=ORANGE).move_to(LEFT * 2.5 + DOWN * 0.9)
        self.play(Create(line), Create(b_up), Write(b_lab), run_time=1.5)
        self.play(Write(first), run_time=1.0)
        self.wait(d[6] - 2.5)
        self.play(FadeOut(line), FadeOut(b_up), FadeOut(b_lab), FadeOut(first), run_time=0.45)

        # seg 7
        eq1 = MathTex(r"5 - 3 = 2", font_size=40).move_to(LEFT * 2.2 + DOWN * 0.1)
        eq2 = MathTex(r"7 - 5 = 2", font_size=40).move_to(RIGHT * 2.2 + DOWN * 0.1)
        self.play(Write(eq1), run_time=1.2)
        self.play(Write(eq2), run_time=1.2)
        self.play(Indicate(eq1), Indicate(eq2), run_time=0.95)
        self.wait(d[7] - 3.35)
        self.play(FadeOut(eq1), FadeOut(eq2), run_time=0.4)

        # seg 8
        free = Text("Any starting value and any step d still work", font_size=30, color=WHITE)
        free.move_to(ORIGIN)
        self.play(Write(free), run_time=2.0)
        self.wait(d[8] - 2.0)
        self.play(FadeOut(free), run_time=0.45)

        # seg 9
        sumup = Text("Same gap every time: linear, predictable growth", font_size=32, color=GOLD)
        sumup.move_to(ORIGIN)
        self.play(Write(sumup), run_time=1.8)
        self.wait(d[9] - 1.8)
        self.play(FadeOut(sumup), run_time=0.4)

        self.wait(0.5)
