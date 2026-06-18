from manim import *

class PascalsTriangleScene(Scene):
    D = [7.1, 7.48, 6.79, 8.66, 8.3, 9.79, 9.07, 9.62, 6.84, 9.84]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Pascal's Triangle", font_size=44, color=BLUE)
        subtitle = Text("Building Patterns Row by Row", font_size=28, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Row 0 ---
        header = Text("Row 0", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        r0 = MathTex("1", font_size=44, color=WHITE).move_to(UP * 2)
        self.play(Write(header), Write(r0))
        self.wait(d[1] - 2)

        # --- Segment 2: Row 1 ---
        header2 = Text("Row 1", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        r1 = VGroup(
            MathTex("1", font_size=44, color=WHITE),
            MathTex("1", font_size=44, color=WHITE),
        ).arrange(RIGHT, buff=1.0).move_to(UP * 1)
        self.play(Transform(header, header2))
        self.play(Write(r1))
        self.wait(d[2] - 2)

        # --- Segment 3: Row 2 with parent arrows ---
        header3 = Text("Row 2", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        r2 = VGroup(
            MathTex("1", font_size=44, color=WHITE),
            MathTex("2", font_size=44, color=YELLOW),
            MathTex("1", font_size=44, color=WHITE),
        ).arrange(RIGHT, buff=0.8).move_to(ORIGIN)
        a1 = Arrow(r1[0].get_bottom(), r2[1].get_top(), color=YELLOW, buff=0.1, stroke_width=2)
        a2 = Arrow(r1[1].get_bottom(), r2[1].get_top(), color=YELLOW, buff=0.1, stroke_width=2)
        plus = MathTex("1+1=2", font_size=28, color=YELLOW).next_to(r2[1], RIGHT, buff=0.8)
        self.play(Transform(header, header3))
        self.play(Write(r2[0]), Write(r2[2]))
        self.play(GrowArrow(a1), GrowArrow(a2))
        self.play(Write(r2[1]), Write(plus))
        self.wait(d[3] - 3.5)
        self.play(FadeOut(a1), FadeOut(a2), FadeOut(plus))

        # --- Segment 4: Row 3 ---
        header4 = Text("Row 3", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        r3 = VGroup(
            MathTex("1", font_size=44, color=WHITE),
            MathTex("3", font_size=44, color=GREEN),
            MathTex("3", font_size=44, color=GREEN),
            MathTex("1", font_size=44, color=WHITE),
        ).arrange(RIGHT, buff=0.7).move_to(DOWN * 1)
        self.play(Transform(header, header4))
        self.play(LaggedStart(*[Write(t) for t in r3], lag_ratio=0.2))
        self.wait(d[4] - 2.5)

        # --- Segment 5: Row 4 with colors ---
        header5 = Text("Row 4", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        colors4 = [WHITE, YELLOW, GREEN, YELLOW, WHITE]
        r4 = VGroup(*[
            MathTex(str(v), font_size=40, color=c)
            for v, c in zip([1, 4, 6, 4, 1], colors4)
        ]).arrange(RIGHT, buff=0.6).move_to(DOWN * 2)
        self.play(Transform(header, header5))
        self.play(LaggedStart(*[Write(t) for t in r4], lag_ratio=0.15))
        self.wait(d[5] - 2.5)
        self.play(FadeOut(header), FadeOut(r0), FadeOut(r1), FadeOut(r2), FadeOut(r3), FadeOut(r4))

        # --- Segment 6: Pattern observation ---
        header = Text("Patterns in Pascal's Triangle", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        p1 = Text("Each edge is always 1", font_size=30, color=WHITE)
        p2 = Text("Each inner number = sum of two parents", font_size=30, color=YELLOW)
        p3 = Text("Row n has n+1 entries", font_size=30, color=GREEN)
        VGroup(p1, p2, p3).arrange(DOWN, buff=0.5)
        self.play(Write(header))
        self.play(FadeIn(p1))
        self.play(FadeIn(p2))
        self.play(FadeIn(p3))
        self.wait(d[6] - 3.5)
        self.play(FadeOut(header), FadeOut(p1), FadeOut(p2), FadeOut(p3))

        # --- Segment 7: Connection to binomial ---
        header = Text("Binomial Coefficients", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        binom = MathTex(r"\binom{n}{k}", font_size=52, color=YELLOW)
        desc = Text("Row n, position k of Pascal's triangle", font_size=30, color=WHITE)
        desc.next_to(binom, DOWN, buff=0.5)
        ex = MathTex(r"\binom{4}{2} = 6", font_size=38, color=GREEN)
        ex.next_to(desc, DOWN, buff=0.5)
        self.play(Write(header), Write(binom))
        self.play(FadeIn(desc))
        self.play(Write(ex))
        self.wait(d[7] - 3.5)
        self.play(FadeOut(header), FadeOut(binom), FadeOut(desc), FadeOut(ex))

        # --- Segment 8: Symmetry ---
        header = Text("Symmetry", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        sym = Text("Each row reads the same\nforwards and backwards", font_size=32, color=WHITE)
        ex = MathTex(r"1 \quad 4 \quad 6 \quad 4 \quad 1", font_size=44, color=YELLOW)
        ex.next_to(sym, DOWN, buff=0.5)
        self.play(Write(header), FadeIn(sym))
        self.play(Write(ex))
        self.wait(d[8] - 2.5)
        self.play(FadeOut(header), FadeOut(sym), FadeOut(ex))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("Pascal's triangle builds each entry\nby summing the two above it", font_size=36, color=GOLD)
        sub = Text("It encodes binomial coefficients and many patterns", font_size=26, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
