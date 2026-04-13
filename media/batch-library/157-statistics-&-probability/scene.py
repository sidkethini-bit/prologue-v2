from manim import *
import numpy as np


class MarbleIndependenceScene(Scene):
    D = [7.4, 5.98, 7.17, 7.78, 6.8, 6.5, 6.88, 7.17, 8.3, 7.1]

    def construct(self):
        d = self.D
        bag = Rectangle(width=1.4, height=1.6, color=BLUE, fill_opacity=0.25, stroke_width=3).shift(LEFT * 4.5)
        d1 = Dot(bag.get_center() + LEFT * 0.25 + UP * 0.15, color=RED, radius=0.12)
        d2 = Dot(bag.get_center() + RIGHT * 0.2 + DOWN * 0.1, color=RED, radius=0.12)
        d3 = Dot(bag.get_center() + UP * 0.05, color=WHITE, radius=0.11)
        bl = Text("3R, 2W", font_size=24, color=WHITE).next_to(bag, DOWN, buff=0.15)

        t0 = Text("Replacement: independent; without: dependent", font_size=30, color=GOLD).to_edge(UP, buff=0.26)
        self.play(Write(t0), run_time=0.95)
        self.wait(max(0.0, d[0] - 0.95))

        self.play(FadeIn(bag), FadeIn(d1), FadeIn(d2), FadeIn(d3), FadeIn(bl), run_time=1.0)
        self.wait(max(0.0, d[1] - 1.0))

        r0 = np.array([1.5, 1.0, 0])
        rR = np.array([0.8, -0.3, 0])
        rW = np.array([2.2, -0.3, 0])
        rR2 = np.array([0.3, -1.6, 0])
        rW2 = np.array([1.3, -1.6, 0])
        rR2b = np.array([1.9, -1.6, 0])
        rW2b = np.array([2.9, -1.6, 0])
        Tr = VGroup(Line(r0, rR), Line(r0, rW), Line(rR, rR2), Line(rR, rW2), Line(rW, rR2b), Line(rW, rW2b))
        tind = Text("With replacement: second draw sees the same mix", font_size=22, color=TEAL).next_to(Tr, RIGHT, buff=0.3)
        self.play(Create(Tr), FadeIn(tind), run_time=1.05)
        self.wait(max(0.0, d[2] - 1.05))

        pr = MathTex(r"P(R_1)\cdot P(R_2\mid\text{same bag})", font_size=26, color=BLUE).to_edge(DOWN, buff=0.32)
        self.play(Write(pr), run_time=0.85)
        self.wait(max(0.0, d[3] - 0.85))
        self.play(FadeOut(pr), run_time=0.5)

        l0 = np.array([4.5, 1.0, 0])
        lR = np.array([3.8, -0.3, 0])
        lW = np.array([5.2, -0.3, 0])
        lRR = np.array([3.4, -1.6, 0])
        lRW = np.array([4.2, -1.6, 0])
        lWR = np.array([4.8, -1.6, 0])
        lWW = np.array([5.6, -1.6, 0])
        Tw = VGroup(Line(l0, lR), Line(l0, lW), Line(lR, lRR), Line(lR, lRW), Line(lW, lWR), Line(lW, lWW))
        tdep = Text("Without replacement: first draw changes counts", font_size=22, color=ORANGE).next_to(Tw, LEFT, buff=0.25)
        self.play(FadeOut(tind), Create(Tw), FadeIn(tdep), run_time=1.0)
        self.wait(max(0.0, d[4] - 1.0))

        cnd = MathTex(r"P(R_2\mid R_1)\neq P(R_2)", font_size=28, color=RED).to_edge(DOWN, buff=0.35)
        self.play(Write(cnd), run_time=0.8)
        self.wait(max(0.0, d[5] - 0.8))
        self.play(FadeOut(cnd), run_time=0.5)

        mul = Text("Multiply along branches for ordered paths", font_size=24, color=GREEN).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(mul), run_time=0.7)
        self.wait(max(0.0, d[6] - 0.7))
        self.play(FadeOut(mul), run_time=0.5)

        addp = Text("Add disjoint paths that end the same way", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(addp), run_time=0.72)
        self.wait(max(0.0, d[7] - 0.72))
        self.play(FadeOut(addp), run_time=0.5)

        cmp = Text("Parallel trees: replacement keeps marginals; without tilts later branches", font_size=20, color=WHITE).to_edge(DOWN, buff=0.18)
        self.play(FadeIn(cmp), run_time=0.85)
        self.wait(max(0.0, d[8] - 0.85))
        self.play(FadeOut(cmp), run_time=0.5)

        fin = Text("Match the story to your experiment before multiplying", font_size=24, color=GOLD).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(fin), run_time=0.75)
        self.wait(max(0.0, d[9] - 0.75))

        self.play(
            FadeOut(t0), FadeOut(bag), FadeOut(d1), FadeOut(d2), FadeOut(d3), FadeOut(bl),
            FadeOut(Tr), FadeOut(Tw), FadeOut(tdep), FadeOut(fin),
            run_time=0.5,
        )
        self.wait(0.5)
