from manim import *


class MultiplicationRuleTreeScene(Scene):
    D = [6.336, 6.000, 5.592, 6.648, 5.928, 7.800, 6.432, 6.552, 6.936, 6.624]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        root = Dot(UP * 2.2 + LEFT * 0.2, radius=0.12, color=WHITE)
        n1 = Dot(LEFT * 2.2 + UP * 0.4, radius=0.1, color=BLUE)
        n2 = Dot(RIGHT * 1.8 + UP * 0.4, radius=0.1, color=BLUE)
        l1 = Line(root.get_center(), n1.get_center(), color=GRAY)
        l2 = Line(root.get_center(), n2.get_center(), color=GRAY)
        t1 = Text("0.4", font_size=24, color=WHITE).next_to(l1, LEFT, buff=0.05).shift(UP * 0.25)
        t2 = Text("0.6", font_size=24, color=WHITE).next_to(l2, RIGHT, buff=0.05).shift(UP * 0.25)

        leaf1 = Dot(LEFT * 3.0 + DOWN * 1.0, radius=0.08, color=GREEN)
        leaf2 = Dot(LEFT * 1.5 + DOWN * 1.0, radius=0.08, color=GREEN)
        l11 = Line(n1.get_center(), leaf1.get_center(), color=GRAY)
        l12 = Line(n1.get_center(), leaf2.get_center(), color=GRAY)
        p11 = Text("0.5", font_size=24).next_to(l11, LEFT, buff=0.02).shift(UP * 0.15)
        p12 = Text("0.5", font_size=24).next_to(l12, RIGHT, buff=0.02).shift(UP * 0.15)

        leaf3 = Dot(RIGHT * 1.0 + DOWN * 1.0, radius=0.08, color=ORANGE)
        leaf4 = Dot(RIGHT * 2.6 + DOWN * 1.0, radius=0.08, color=ORANGE)
        l21 = Line(n2.get_center(), leaf3.get_center(), color=GRAY)
        l22 = Line(n2.get_center(), leaf4.get_center(), color=GRAY)
        p21 = Text("0.3", font_size=24).next_to(l21, LEFT, buff=0.02).shift(UP * 0.12)
        p22 = Text("0.7", font_size=24).next_to(l22, RIGHT, buff=0.02).shift(UP * 0.12)

        e = 0.0
        title = Text("Multiplication rule on a probability tree", font_size=30, color=GOLD).to_edge(UP, buff=0.15)
        self.play(Write(title), run_time=0.6)
        e += 0.6
        self.wseg(0, e)

        e = 0.0
        self.play(FadeIn(root), run_time=0.55)
        e += 0.55
        self.wseg(1, e)

        e = 0.0
        self.play(Create(l1), Create(l2), FadeIn(n1), FadeIn(n2), Write(t1), Write(t2), run_time=0.85)
        e += 0.85
        self.wseg(2, e)

        e = 0.0
        self.play(Create(l11), Create(l12), FadeIn(leaf1), FadeIn(leaf2), Write(p11), Write(p12), run_time=0.85)
        e += 0.85
        self.wseg(3, e)

        e = 0.0
        self.play(Create(l21), Create(l22), FadeIn(leaf3), FadeIn(leaf4), Write(p21), Write(p22), run_time=0.85)
        e += 0.85
        self.wseg(4, e)

        e = 0.0
        prod = MathTex(r"0.4 \times 0.5 = 0.20", font_size=30).to_edge(DOWN, buff=0.35)
        self.play(Write(prod), run_time=0.65)
        e += 0.65
        self.play(Indicate(VGroup(l1, l11), scale_factor=1.02), run_time=0.65)
        e += 0.65
        self.wseg(5, e)

        e = 0.0
        cond = MathTex(r"P(A\cap B)=P(B)\,P(A\mid B)", font_size=28).move_to(prod).shift(UP * 0.05)
        self.play(Transform(prod, cond), run_time=0.7)
        e += 0.7
        self.wseg(6, e)

        e = 0.0
        ind = Text("Independent stages repeat the same branch chances", font_size=24, color=TEAL).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(ind), run_time=0.6)
        e += 0.6
        self.wseg(7, e)

        e = 0.0
        dep = Text("Dependent stages relabel downstream branches", font_size=24, color=YELLOW).move_to(ind)
        self.play(Transform(ind, dep), run_time=0.6)
        e += 0.6
        self.wseg(8, e)

        e = 0.0
        fin = Text("Multiply along a path for joint probability", font_size=26, color=GOLD).move_to(ind)
        self.play(Transform(ind, fin), run_time=0.6)
        e += 0.6
        self.play(Indicate(root, scale_factor=1.3), run_time=0.55)
        e += 0.55
        self.wseg(9, e)
        self.wait(0.5)
