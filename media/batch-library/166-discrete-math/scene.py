from manim import *


class InclusionExclusionScene(Scene):
    D = [5.808, 6.024, 6.384, 6.816, 5.904, 5.928, 5.568, 5.016, 5.016, 4.876]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Inclusion–exclusion", font_size=38, color=BLUE).to_edge(UP, buff=0.15)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        U = Rectangle(width=6, height=3.2, color=GRAY_B, stroke_width=2).shift(DOWN * 0.15)
        c1 = Circle(radius=1.05, color=BLUE, stroke_width=3, fill_opacity=0.25, fill_color=BLUE).shift(LEFT * 0.85 + DOWN * 0.1)
        c2 = Circle(radius=1.05, color=RED, stroke_width=3, fill_opacity=0.25, fill_color=RED).shift(RIGHT * 0.85 + DOWN * 0.1)
        self.play(Create(U), run_time=0.55)
        self.play(FadeIn(c1), FadeIn(c2), run_time=0.55)
        e += 1.1
        self.wseg(1, e)

        e = 0.0
        f1 = Text("A", font_size=28, color=BLUE).move_to(c1.get_center() + LEFT * 0.45)
        f2 = Text("B", font_size=28, color=RED).move_to(c2.get_center() + RIGHT * 0.45)
        self.play(Write(f1), Write(f2), run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        eq = MathTex("|A \\cup B|", "=", "|A|", "+", "|B|", "-", "|A \\cap B|", font_size=32).to_edge(DOWN, buff=0.2)
        self.play(Write(eq), run_time=0.6)
        e += 0.6
        self.wseg(3, e)

        e = 0.0
        self.play(Indicate(c1, scale_factor=1.05), run_time=0.55)
        self.play(Indicate(c2, scale_factor=1.05), run_time=0.55)
        self.play(Indicate(VGroup(c1, c2), scale_factor=1.03), run_time=0.55)
        e += 1.65
        self.wseg(4, e)

        e = 0.0
        self.play(Indicate(eq[6], color=YELLOW, scale_factor=1.08), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        cap = Text("Subtract the overlap counted twice", font_size=26, color=YELLOW).next_to(eq, UP, buff=0.35)
        self.play(FadeIn(cap), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        self.play(Indicate(VGroup(c1, c2), scale_factor=1.04), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(eq, scale_factor=1.02), run_time=0.5)
        e += 0.5
        self.wseg(8, e)

        e = 0.0
        fin = Text("Alternating sums fix double counting", font_size=26, color=GOLD).move_to(cap)
        self.play(ReplacementTransform(cap, fin), run_time=0.5)
        e += 0.5
        self.wseg(9, e)
        self.wait(0.5)
