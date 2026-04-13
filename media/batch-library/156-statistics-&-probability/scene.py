from manim import *
import numpy as np


class CombPermTreeScene(Scene):
    D = [8.07, 7.17, 8.22, 8.38, 7.78, 6.8, 6.95, 7.17, 6.88, 6.88]

    def construct(self):
        d = self.D
        t0 = Text("Permutations vs combinations (counting trees)", font_size=32, color=GOLD).to_edge(UP, buff=0.26)
        self.play(Write(t0), run_time=0.95)
        self.wait(max(0.0, d[0] - 0.95))

        p1 = np.array([-3.0, 1.2, 0])
        p2 = np.array([-3.8, -0.2, 0])
        p3 = np.array([-2.2, -0.2, 0])
        p4 = np.array([-4.4, -1.6, 0])
        p5 = np.array([-3.2, -1.6, 0])
        p6 = np.array([-2.0, -1.6, 0])
        p7 = np.array([-0.8, -1.6, 0])
        L = VGroup(
            Line(p1, p2), Line(p1, p3),
            Line(p2, p4), Line(p2, p5), Line(p3, p6), Line(p3, p7),
        )
        lab = VGroup(
            Text("n choices", font_size=22).move_to(p1 + UP * 0.35),
            Text("n−1", font_size=22).move_to((p2 + p3) / 2 + UP * 0.25),
        )
        self.play(Create(L), FadeIn(lab), run_time=1.05)
        self.wait(max(0.0, d[1] - 1.05))

        perm = MathTex(r"P(n,k)=n(n-1)\cdots", font_size=30, color=BLUE).to_edge(DOWN, buff=0.35)
        self.play(Write(perm), run_time=0.85)
        self.wait(max(0.0, d[2] - 0.85))
        self.play(FadeOut(perm), run_time=0.5)

        comb = MathTex(r"C(n,k)=\frac{P(n,k)}{k!}", font_size=34, color=GREEN).to_edge(DOWN, buff=0.35)
        self.play(Write(comb), run_time=0.9)
        self.wait(max(0.0, d[3] - 0.9))
        self.play(FadeOut(comb), run_time=0.5)

        tree = Text("Tree depth = stages; multiply along a path", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(tree), run_time=0.7)
        self.wait(max(0.0, d[4] - 0.7))
        self.play(FadeOut(tree), run_time=0.5)

        dep = Text("Each level is another slot or draw", font_size=26, color=TEAL).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(dep), run_time=0.68)
        self.wait(max(0.0, d[5] - 0.68))
        self.play(FadeOut(dep), run_time=0.5)

        add = Text("Disjoint final leaves have probabilities that add", font_size=24, color=ORANGE).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(add), run_time=0.75)
        self.wait(max(0.0, d[6] - 0.75))
        self.play(FadeOut(add), run_time=0.5)

        cond = Text("Label edges with conditional probabilities if needed", font_size=22, color=WHITE).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(cond), run_time=0.78)
        self.wait(max(0.0, d[7] - 0.78))
        self.play(FadeOut(cond), run_time=0.5)

        both = Text("Same tree supports counting and probability", font_size=26, color=MAROON_B).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(both), run_time=0.72)
        self.wait(max(0.0, d[8] - 0.72))
        self.play(FadeOut(both), run_time=0.5)

        fin = Text("Order matters ⇒ permutations; ignore order ⇒ combinations", font_size=22, color=GOLD).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(fin), run_time=0.85)
        self.wait(max(0.0, d[9] - 0.85))

        self.play(FadeOut(t0), FadeOut(L), FadeOut(lab), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
