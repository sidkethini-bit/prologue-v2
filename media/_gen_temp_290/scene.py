from manim import *


class AdditionRuleVennScene(Scene):
    D = [6.384, 6.984, 6.816, 5.808, 6.384, 6.408, 6.792, 6.672, 6.456, 6.336]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        c1 = Circle(radius=1.35, color=BLUE, stroke_width=4, fill_opacity=0.22).shift(LEFT * 0.55)
        c2 = Circle(radius=1.35, color=GREEN, stroke_width=4, fill_opacity=0.22).shift(RIGHT * 0.55)

        e = 0.0
        title = Text("Addition rule with a Venn diagram", font_size=34, color=GOLD).to_edge(UP, buff=0.2)
        self.play(Write(title), run_time=0.65)
        e += 0.65
        self.wseg(0, e)

        e = 0.0
        self.play(Create(c1), Create(c2), run_time=0.85)
        e += 0.85
        la = Text("A", font_size=32, color=BLUE).next_to(c1, LEFT, buff=0.05)
        lb = Text("B", font_size=32, color=GREEN).next_to(c2, RIGHT, buff=0.05)
        self.play(Write(la), Write(lb), run_time=0.65)
        e += 0.65
        self.wseg(1, e)

        e = 0.0
        only_a = Text("A only", font_size=24, color=BLUE).move_to(c1.get_center() + LEFT * 0.55)
        only_b = Text("B only", font_size=24, color=GREEN).move_to(c2.get_center() + RIGHT * 0.55)
        self.play(Write(only_a), Write(only_b), run_time=0.65)
        e += 0.65
        self.wseg(2, e)

        e = 0.0
        mid = Text("A ∩ B", font_size=26, color=YELLOW).move_to(ORIGIN)
        self.play(Write(mid), run_time=0.55)
        e += 0.55
        self.wseg(3, e)

        e = 0.0
        eq1 = MathTex(r"P(A) + P(B)", font_size=32).to_edge(DOWN, buff=0.45).shift(LEFT * 0.8)
        self.play(Write(eq1), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        eq2 = MathTex(r"P(A) + P(B) - P(A \cap B)", font_size=32).move_to(eq1)
        self.play(Transform(eq1, eq2), run_time=0.65)
        e += 0.65
        self.wseg(5, e)

        e = 0.0
        eq3 = MathTex(r"P(A \cup B) = P(A) + P(B) - P(A \cap B)", font_size=28).move_to(eq1).shift(UP * 0.15)
        self.play(Transform(eq1, eq3), run_time=0.75)
        e += 0.75
        self.wseg(6, e)

        e = 0.0
        dis = Text("Disjoint events: overlap empty → no subtraction", font_size=24, color=WHITE).to_edge(DOWN, buff=0.15)
        self.play(FadeIn(dis), run_time=0.65)
        e += 0.65
        self.wseg(7, e)

        e = 0.0
        dis2 = Text("No lens means P(A ∩ B) = 0", font_size=24, color=TEAL).move_to(dis)
        self.play(Transform(dis, dis2), run_time=0.6)
        e += 0.6
        self.wseg(8, e)

        e = 0.0
        fin = Text("Venn shading shows inclusion–exclusion", font_size=26, color=GOLD).move_to(dis)
        self.play(Transform(dis, fin), run_time=0.55)
        e += 0.55
        self.play(Indicate(mid, scale_factor=1.1), run_time=0.55)
        e += 0.55
        self.wseg(9, e)
        self.wait(0.5)
