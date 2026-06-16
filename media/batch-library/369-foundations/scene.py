from manim import *

class EqualityScaleScene(Scene):
    D = [7.77, 7.94, 9.74, 7.05, 8.83, 10.1, 6.84, 9.24, 11.88, 8.8]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Equality", font_size=44, color=BLUE)
        subtitle = Text("Balancing Both Sides", font_size=30, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Balance scale ---
        header = Text("A Balance Scale", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        base = Triangle(fill_opacity=0.5, fill_color=GREY, color=WHITE).scale(0.5).move_to(DOWN * 1.5)
        beam = Line(LEFT * 3, RIGHT * 3, color=WHITE, stroke_width=4).move_to(DOWN * 0.5)
        left_pan = Line(LEFT * 0.5, RIGHT * 0.5, color=WHITE, stroke_width=3).move_to(beam.get_left() + DOWN * 0.5)
        right_pan = Line(LEFT * 0.5, RIGHT * 0.5, color=WHITE, stroke_width=3).move_to(beam.get_right() + DOWN * 0.5)
        l_string = Line(beam.get_left(), left_pan.get_center(), color=GREY, stroke_width=2)
        r_string = Line(beam.get_right(), right_pan.get_center(), color=GREY, stroke_width=2)
        scale = VGroup(base, beam, left_pan, right_pan, l_string, r_string)
        self.play(Write(header), FadeIn(scale))
        self.wait(d[1] - 2)

        # --- Segment 2: Put 5 on left ---
        left_val = MathTex("5", font_size=44, color=YELLOW).next_to(left_pan, UP, buff=0.2)
        self.play(FadeIn(left_val))
        self.wait(d[2] - 1)

        # --- Segment 3: Put 5 on right → balanced ---
        right_val = MathTex("5", font_size=44, color=YELLOW).next_to(right_pan, UP, buff=0.2)
        balanced = Text("Balanced = Equal!", font_size=32, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(right_val))
        self.play(Write(balanced))
        self.wait(d[3] - 2)
        self.play(FadeOut(balanced))

        # --- Segment 4: Add 3 to left → tips ---
        plus_left = MathTex("+3", font_size=36, color=RED).next_to(left_val, UP, buff=0.2)
        tipped = Text("Scale tips! Unequal!", font_size=32, color=RED).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(plus_left))
        self.play(beam.animate.rotate(-0.15, about_point=beam.get_center()), Write(tipped))
        self.wait(d[4] - 2.5)
        self.play(FadeOut(tipped))

        # --- Segment 5: Add 3 to right → balanced again ---
        plus_right = MathTex("+3", font_size=36, color=GREEN).next_to(right_val, UP, buff=0.2)
        balanced2 = Text("Balanced again!", font_size=32, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(plus_right))
        self.play(beam.animate.rotate(0.15, about_point=beam.get_center()), Write(balanced2))
        self.wait(d[5] - 2.5)
        self.play(FadeOut(balanced2), FadeOut(header), FadeOut(scale), FadeOut(left_val), FadeOut(right_val), FadeOut(plus_left), FadeOut(plus_right))

        # --- Segment 6: The golden rule ---
        header = Text("The Golden Rule of Equations", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        rule = Text("Whatever you do to one side,\nyou must do to the other", font_size=34, color=YELLOW)
        self.play(Write(header), Write(rule))
        self.wait(d[6] - 2)
        self.play(FadeOut(header), FadeOut(rule))

        # --- Segment 7: Equation example ---
        header = Text("Example", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        eq1 = MathTex(r"x + 3 = 10", font_size=44, color=WHITE)
        eq2 = MathTex(r"x + 3 - 3 = 10 - 3", font_size=40, color=YELLOW)
        eq2.next_to(eq1, DOWN, buff=0.5)
        eq3 = MathTex(r"x = 7", font_size=48, color=GREEN)
        eq3.next_to(eq2, DOWN, buff=0.5)
        self.play(Write(header), Write(eq1))
        self.play(Write(eq2))
        self.play(Write(eq3))
        self.wait(d[7] - 3.5)
        self.play(FadeOut(header), FadeOut(eq1), FadeOut(eq2), FadeOut(eq3))

        # --- Segment 8: Operations preserve equality ---
        header = Text("Equality-Preserving Operations", font_size=36, color=BLUE).to_edge(UP, buff=0.5)
        ops = VGroup(
            Text("Add the same to both sides", font_size=28, color=WHITE),
            Text("Subtract the same from both sides", font_size=28, color=WHITE),
            Text("Multiply both sides by the same", font_size=28, color=WHITE),
            Text("Divide both sides by the same (not 0)", font_size=28, color=WHITE),
        ).arrange(DOWN, buff=0.35)
        self.play(Write(header))
        self.play(LaggedStart(*[FadeIn(o) for o in ops], lag_ratio=0.3))
        self.wait(d[8] - 2.5)
        self.play(FadeOut(header), FadeOut(ops))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("Equality means both sides\nhave the same value", font_size=36, color=GOLD)
        sub = Text("Keep the balance: same operation on both sides", font_size=28, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
