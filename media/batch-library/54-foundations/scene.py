from manim import *


class GeometricSequencesScene(Scene):
    D = [5.23, 4.4, 5.15, 4.25, 5.53, 5.45, 5.23, 5.6, 3.88, 4.7]

    def construct(self):
        d = self.D

        # seg 0
        title = Text("Geometric sequences", font_size=44, color=TEAL)
        title.to_edge(UP, buff=0.4)
        sub = Text("Multiply by the same ratio each step", font_size=30, color=WHITE)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(Write(title), run_time=1.4)
        self.play(FadeIn(sub), run_time=1.2)
        self.wait(d[0] - 2.6)
        self.play(FadeOut(sub), run_time=0.4)

        # seg 1
        r_lbl = MathTex(r"r", font_size=56, color=YELLOW)
        r_lbl.next_to(title, DOWN, buff=0.45)
        r_txt = Text("common ratio", font_size=28, color=YELLOW)
        r_txt.next_to(r_lbl, DOWN, buff=0.2)
        self.play(Write(r_lbl), run_time=1.0)
        self.play(FadeIn(r_txt), run_time=1.0)
        self.wait(d[1] - 2.0)
        self.play(FadeOut(r_lbl), FadeOut(r_txt), run_time=0.4)

        # seg 2 — setup bars base a1=2, r=3
        bw = 0.65
        base = DOWN * 2.2
        h1, h2, h3 = 0.55, 1.65, 4.95
        b1 = Rectangle(width=bw, height=h1, color=BLUE, fill_opacity=0.7).align_to(base, DOWN)
        b1.shift(LEFT * 2.8)
        v1 = MathTex(r"2", font_size=32, color=WHITE).next_to(b1, UP, buff=0.15)
        self.play(FadeIn(b1), Write(v1), run_time=1.4)
        self.wait(d[2] - 1.4)

        # seg 3
        b2 = Rectangle(width=bw, height=h2, color=GREEN, fill_opacity=0.7).align_to(base, DOWN)
        b2.next_to(b1, RIGHT, buff=0.5)
        b3 = Rectangle(width=bw, height=h3, color=RED, fill_opacity=0.7).align_to(base, DOWN)
        b3.next_to(b2, RIGHT, buff=0.5)
        v2 = MathTex(r"6", font_size=32, color=WHITE).next_to(b2, UP, buff=0.15)
        v3 = MathTex(r"18", font_size=30, color=WHITE).next_to(b3, UP, buff=0.15)
        self.play(FadeIn(b2), Write(v2), run_time=1.1)
        self.play(FadeIn(b3), Write(v3), run_time=1.2)
        self.wait(d[3] - 2.3)

        # seg 4
        times = MathTex(r"\times 3", font_size=30, color=YELLOW)
        times.move_to(UP * 0.35)
        self.play(Write(times), run_time=0.9)
        self.play(Indicate(VGroup(b1, b2, b3), scale_factor=1.05), run_time=1.2)
        self.wait(d[4] - 2.1)
        self.play(
            FadeOut(times),
            FadeOut(title),
            FadeOut(b1),
            FadeOut(b2),
            FadeOut(b3),
            FadeOut(v1),
            FadeOut(v2),
            FadeOut(v3),
            run_time=0.55,
        )

        # seg 5
        form = MathTex(r"a_n", r"=", r"a_1", r"\cdot", r"r^{n-1}", font_size=40)
        form[0].set_color(BLUE)
        form[2].set_color(ORANGE)
        form[4].set_color(YELLOW)
        form.move_to(UP * 0.25)
        self.play(Write(form), run_time=2.5)
        self.wait(d[5] - 2.5)
        self.play(FadeOut(form), run_time=0.45)

        # seg 6 — shrink: r=0.5, 8,4,2
        base2 = DOWN * 2.0
        s1 = Rectangle(width=bw, height=3.2, color=MAROON, fill_opacity=0.65).align_to(base2, DOWN).shift(LEFT * 2.5)
        s2 = Rectangle(width=bw, height=1.6, color=PURPLE, fill_opacity=0.65).align_to(base2, DOWN).next_to(s1, RIGHT, buff=0.45)
        s3 = Rectangle(width=bw, height=0.8, color=GREY_B, fill_opacity=0.65).align_to(base2, DOWN).next_to(s2, RIGHT, buff=0.45)
        n8 = MathTex(r"8", font_size=30).next_to(s1, UP, buff=0.12)
        n4 = MathTex(r"4", font_size=30).next_to(s2, UP, buff=0.12)
        n2 = MathTex(r"2", font_size=30).next_to(s3, UP, buff=0.12)
        rl = MathTex(r"0 < r < 1", font_size=34, color=YELLOW).to_edge(UP, buff=0.5)
        self.play(Write(rl), run_time=1.0)
        self.play(FadeIn(s1), Write(n8), run_time=0.85)
        self.play(FadeIn(s2), Write(n4), run_time=0.85)
        self.play(FadeIn(s3), Write(n2), run_time=0.85)
        self.wait(d[6] - 3.55)
        self.play(FadeOut(rl), FadeOut(s1), FadeOut(s2), FadeOut(s3), FadeOut(n8), FadeOut(n4), FadeOut(n2), run_time=0.45)

        # seg 7
        cmp = Text("Multiply each step, do not add a fixed constant", font_size=28, color=WHITE)
        cmp.move_to(ORIGIN)
        self.play(Write(cmp), run_time=2.0)
        self.wait(d[7] - 2.0)
        self.play(FadeOut(cmp), run_time=0.45)

        # seg 8
        ratio = MathTex(r"\frac{6}{2} = 3,\quad \frac{18}{6} = 3", font_size=34, color=GOLD)
        ratio.move_to(ORIGIN)
        self.play(Write(ratio), run_time=1.8)
        self.wait(d[8] - 1.8)
        self.play(FadeOut(ratio), run_time=0.45)

        # seg 9
        end = Text("Find r to decode exponential-style patterns", font_size=32, color=TEAL)
        end.move_to(ORIGIN)
        self.play(Write(end), run_time=1.6)
        self.wait(d[9] - 1.6)
        self.play(FadeOut(end), run_time=0.45)

        self.wait(0.5)
