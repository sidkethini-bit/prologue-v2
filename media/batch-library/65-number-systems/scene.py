from manim import *


class PowersOfIScene(Scene):
    D = [7.31, 5.21, 4.53, 5.95, 4.59, 5.27, 5.68, 5.55, 4.53, 5.31]

    def construct(self):
        d = self.D
        title = Text("Powers of i", font_size=42, color=BLUE)
        title.to_edge(UP)
        axes = Axes(
            x_range=[-1.5, 1.5, 1],
            y_range=[-1.5, 1.5, 1],
            x_length=6,
            y_length=6,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.25)
        self.play(Write(title), run_time=0.85)
        self.play(Create(axes), run_time=1.0)
        self.wait(d[0] - 1.85)

        def pt(x, y):
            return axes.c2p(x, y)

        p1 = Dot(pt(1, 0), color=YELLOW, radius=0.14)
        l1 = MathTex(r"1 = i^0", font_size=34, color=YELLOW).next_to(p1, DR, buff=0.1)
        self.play(GrowFromCenter(p1), FadeIn(l1), run_time=0.85)
        self.wait(d[1] - 0.85)

        pi = Dot(pt(0, 1), color=GREEN, radius=0.14)
        li = MathTex(r"i", font_size=40, color=GREEN).next_to(pi, UL, buff=0.1)
        self.play(GrowFromCenter(pi), FadeIn(li), run_time=0.8)
        self.wait(d[2] - 0.8)

        pm1 = Dot(pt(-1, 0), color=ORANGE, radius=0.14)
        lm1 = MathTex(r"i^2=-1", font_size=32, color=ORANGE).next_to(pm1, DL, buff=0.1)
        self.play(GrowFromCenter(pm1), FadeIn(lm1), run_time=0.85)
        self.wait(d[3] - 0.85)

        pmi = Dot(pt(0, -1), color=PURPLE, radius=0.14)
        lmi = MathTex(r"i^3=-i", font_size=30, color=PURPLE).next_to(pmi, DL, buff=0.1)
        self.play(GrowFromCenter(pmi), FadeIn(lmi), run_time=0.85)
        self.wait(d[4] - 0.85)

        cyc = MathTex(r"i^4 = 1", font_size=40).to_edge(DOWN)
        self.play(Write(cyc), run_time=0.85)
        self.wait(d[5] - 0.85)

        self.play(FadeOut(cyc), run_time=0.5)
        rot = Text("Multiply by i → 90° rotation", font_size=30).to_edge(DOWN)
        arr = Arrow(pt(1, 0), pt(0, 1), buff=0.12, color=RED, stroke_width=4)
        self.play(Create(arr), FadeIn(rot), run_time=0.9)
        self.wait(d[6] - 0.9 - 0.5)

        self.play(FadeOut(arr), FadeOut(rot), run_time=0.5)
        seq = Text("1 → i → −1 → −i → 1 …", font_size=34, color=BLUE).to_edge(DOWN)
        self.play(Write(seq), run_time=0.95)
        self.wait(d[7] - 0.95 - 0.5)

        self.play(FadeOut(seq), run_time=0.5)
        sh = Text("Shortcut for simplifying powers of i", font_size=30).to_edge(DOWN)
        self.play(FadeIn(sh), run_time=0.75)
        self.wait(d[8] - 0.75 - 0.5)

        self.play(FadeOut(sh), run_time=0.5)
        fin = Text("Cycle of length four forever", font_size=34).to_edge(DOWN)
        self.play(Write(fin), run_time=0.85)
        self.wait(d[9] - 0.85 - 0.5)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
