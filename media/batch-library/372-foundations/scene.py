from manim import *


class BiconditionalScene(Scene):
    D = [4.62, 5.75, 4.62, 5.38, 4.85, 3.95, 5.15, 6.5, 5.75, 5.53]

    def construct(self):
        d = self.D
        title = Text("Biconditional (if and only if)", font_size=44, color=BLUE)
        self.play(Write(title), run_time=2.0)
        self.wait(d[0] - 2.0)

        self.play(FadeOut(title), run_time=0.35)
        p_lab = Text("P", font_size=40, color=YELLOW)
        q_lab = Text("Q", font_size=40, color=GREEN)
        pair = VGroup(p_lab, q_lab).arrange(RIGHT, buff=2.0)
        self.play(FadeIn(pair), run_time=0.55)
        self.wait(d[1] - 0.55 - 0.35)

        brace = Brace(pair, DOWN, color=GRAY)
        btxt = Text("same truth pattern", font_size=28).next_to(brace, DOWN)
        self.play(Create(brace), FadeIn(btxt), run_time=0.7)
        self.wait(d[2] - 0.7)

        self.play(FadeOut(brace), FadeOut(btxt), FadeOut(pair), run_time=0.35)
        arrow_tex = MathTex(r"P \leftrightarrow Q", font_size=48)
        iff_txt = Text("if and only if", font_size=28).next_to(arrow_tex, DOWN)
        grp = VGroup(arrow_tex, iff_txt)
        self.play(Write(arrow_tex), run_time=1.0)
        self.play(FadeIn(iff_txt), run_time=0.45)
        self.wait(d[3] - 1.8)

        self.play(FadeOut(grp), run_time=0.35)
        row1 = VGroup(Text("P true", font_size=32, color=YELLOW), Text("Q true", font_size=32, color=GREEN)).arrange(RIGHT, buff=1.2)
        self.play(FadeIn(row1), run_time=0.55)
        self.wait(d[4] - 0.55 - 0.35)

        row2 = VGroup(Text("P false", font_size=32, color=YELLOW), Text("Q false", font_size=32, color=GREEN)).arrange(RIGHT, buff=1.0)
        row2.next_to(row1, DOWN, buff=0.5)
        self.play(FadeIn(row2), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(row1), FadeOut(row2), run_time=0.35)
        hdr = Text("P    Q    P↔Q", font_size=30, font="monospace")
        hdr.to_edge(UP)
        self.play(Write(hdr), run_time=0.55)
        self.wait(d[6] - 0.55 - 0.35)

        r0 = Text("T    T     T", font_size=28, font="monospace")
        r1 = Text("T    F     F", font_size=28, font="monospace")
        r2 = Text("F    T     F", font_size=28, font="monospace")
        r3 = Text("F    F     T", font_size=28, font="monospace")
        tbl = VGroup(r0, r1, r2, r3).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        tbl.next_to(hdr, DOWN, buff=0.4)
        box = SurroundingRectangle(VGroup(hdr, tbl), color=BLUE, buff=0.2)
        self.play(Create(box), FadeIn(tbl), run_time=0.85)
        self.wait(d[7] - 0.85)

        hi = SurroundingRectangle(r1, color=RED, buff=0.08)
        hi2 = SurroundingRectangle(r2, color=RED, buff=0.08)
        self.play(Create(hi), Create(hi2), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(FadeOut(hi), FadeOut(hi2), FadeOut(box), FadeOut(tbl), FadeOut(hdr), run_time=0.45)
        take = Text("P and Q always agree in truth value", font_size=34, color=BLUE)
        self.play(Write(take), run_time=1.1)
        self.wait(d[9] - 1.1 - 0.45)

        self.play(FadeOut(take), FadeOut(pair), run_time=0.45)
        self.wait(0.5)
