from manim import *


class PigeonholePrincipleScene(Scene):
    D = [6.264, 5.928, 5.688, 5.976, 6.816, 5.352, 5.952, 5.424, 6.048, 5.764]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Pigeonhole principle", font_size=38, color=BLUE).to_edge(UP, buff=0.18)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        n = 4
        boxes = VGroup()
        for i in range(n):
            sq = Rectangle(width=0.95, height=0.85, color=GRAY_B, stroke_width=3).shift(LEFT * 2.0 + RIGHT * i * 1.15)
            lab = Text(str(i + 1), font_size=24, color=WHITE).next_to(sq, DOWN, buff=0.12)
            boxes.add(VGroup(sq, lab))
        self.play(*[FadeIn(b) for b in boxes], run_time=0.55)
        e += 0.55
        self.wseg(1, e)

        e = 0.0
        objs = VGroup(*[Dot(LEFT * 2.0 + RIGHT * j * 1.15 + UP * 1.35, radius=0.1, color=TEAL) for j in range(n)])
        self.play(*[FadeIn(o) for o in objs], run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        for j in range(n):
            self.play(Transform(objs[j], Dot(boxes[j][0].get_center(), radius=0.1, color=TEAL)), run_time=0.5)
        e += 2.0
        self.wseg(3, e)

        e = 0.0
        extra = Dot(UP * 1.35 + RIGHT * 0.4, radius=0.12, color=RED)
        self.play(FadeIn(extra), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        self.play(Indicate(extra, scale_factor=1.4), run_time=0.55)
        tgt = boxes[1][0].get_center()
        self.play(Transform(extra, Dot(tgt, radius=0.12, color=RED)), run_time=0.55)
        self.play(Indicate(boxes[1][0], color=RED, scale_factor=1.08), run_time=0.55)
        e += 1.65
        self.wseg(5, e)

        e = 0.0
        cap = Text("Some box holds at least two", font_size=28, color=RED).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(cap), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        cap2 = Text("Counting duplicates and collisions", font_size=26, color=WHITE).move_to(cap)
        self.play(ReplacementTransform(cap, cap2), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(VGroup(objs, extra), scale_factor=1.05), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("n plus one objects, n boxes: overlap forced", font_size=24, color=GOLD).move_to(cap2)
        self.play(ReplacementTransform(cap2, fin), run_time=0.55)
        e += 0.55
        self.wseg(9, e)
        self.wait(0.5)
