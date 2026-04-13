from manim import *


class ConditionalProbabilityAreaScene(Scene):
    D = [6.672, 6.120, 6.888, 6.288, 6.936, 6.912, 5.448, 6.504, 6.288, 5.952]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        full = Rectangle(width=6, height=3.2, color=WHITE, stroke_width=3, fill_opacity=0.08).shift(DOWN * 0.1)
        brect = Rectangle(width=3.5, height=2.2, color=BLUE, stroke_width=3, fill_opacity=0.35).move_to(full.get_center() + RIGHT * 0.35)
        a_rect = Rectangle(width=2.8, height=1.3, color=RED, stroke_width=3, fill_opacity=0.45)
        a_rect.move_to(brect.get_corner(UL) + RIGHT * 0.9 + DOWN * 0.45)

        e = 0.0
        title = Text("Conditional probability as reweighted area", font_size=30, color=GOLD).to_edge(UP, buff=0.2)
        self.play(Write(title), run_time=0.65)
        e += 0.65
        self.wseg(0, e)

        e = 0.0
        lab = Text("Sample space (total area = 1)", font_size=24, color=WHITE).next_to(full, DOWN, buff=0.25)
        self.play(Create(full), Write(lab), run_time=0.75)
        e += 0.75
        self.wseg(1, e)

        e = 0.0
        self.play(FadeIn(brect), run_time=0.65)
        e += 0.65
        lb = Text("Event B: restrict to this slice", font_size=24, color=BLUE).move_to(lab)
        self.play(Transform(lab, lb), run_time=0.6)
        e += 0.6
        self.wseg(2, e)

        e = 0.0
        self.play(FadeIn(a_rect), run_time=0.65)
        e += 0.65
        la = Text("A ∩ B: both occur inside B", font_size=24, color=YELLOW).move_to(lab)
        self.play(Transform(lab, la), run_time=0.6)
        e += 0.6
        self.wseg(3, e)

        e = 0.0
        form = MathTex(r"P(A\mid B) = \frac{P(A \cap B)}{P(B)}", font_size=32).to_edge(DOWN, buff=0.35)
        self.play(Write(form), run_time=0.75)
        e += 0.75
        self.wseg(4, e)

        e = 0.0
        self.play(Indicate(a_rect, scale_factor=1.05), Indicate(brect, scale_factor=1.03), run_time=0.75)
        e += 0.75
        self.wseg(5, e)

        e = 0.0
        note = Text("B becomes the new whole; rescale sub-areas", font_size=24, color=TEAL).next_to(form, UP, buff=0.2)
        self.play(Write(note), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        self.play(FadeOut(note), run_time=0.5)
        e += 0.5
        n2 = Text("If A misses B entirely, P(A|B) = 0", font_size=24, color=WHITE).to_edge(DOWN, buff=0.5)
        self.play(Write(n2), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        n3 = Text("If A contains all of B, P(A|B) = 1", font_size=24, color=WHITE).move_to(n2)
        self.play(Transform(n2, n3), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Area diagrams show re-normalization", font_size=26, color=GOLD).move_to(n2)
        self.play(Transform(n2, fin), run_time=0.55)
        e += 0.55
        self.play(Indicate(form, scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(9, e)
        self.wait(0.5)
