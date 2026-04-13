from manim import *


class DeMorganVennScene(Scene):
    D = [5.664, 5.952, 6.456, 5.448, 5.496, 5.496, 5.088, 5.472, 5.208, 4.66]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("De Morgan with sets", font_size=34, color=BLUE).to_edge(UP, buff=0.12)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        U = Rectangle(width=6.2, height=3.3, color=GRAY_B, stroke_width=2).shift(DOWN * 0.1)
        c1 = Circle(radius=1.0, color=BLUE, stroke_width=3, fill_opacity=0.22, fill_color=BLUE).shift(LEFT * 0.75 + DOWN * 0.05)
        c2 = Circle(radius=1.0, color=RED, stroke_width=3, fill_opacity=0.22, fill_color=RED).shift(RIGHT * 0.75 + DOWN * 0.05)
        self.play(Create(U), run_time=0.55)
        self.play(FadeIn(c1), FadeIn(c2), run_time=0.55)
        e += 1.1
        self.wseg(1, e)

        e = 0.0
        law = MathTex("(A \\cup B)^c", "=", "A^c", "\\cap", "B^c", font_size=36).shift(UP * 2.25)
        self.play(Write(law), run_time=0.6)
        e += 0.6
        self.wseg(2, e)

        e = 0.0
        self.play(Indicate(VGroup(c1, c2), scale_factor=1.04), run_time=0.55)
        e += 0.55
        self.wseg(3, e)

        e = 0.0
        self.play(Indicate(law[0], scale_factor=1.06), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        self.play(Indicate(law[4], scale_factor=1.06), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        cap = Text("Complement swaps union with intersection", font_size=24, color=TEAL).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(cap), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        law2 = MathTex("(A \\cap B)^c", "=", "A^c", "\\cup", "B^c", font_size=34, color=YELLOW).next_to(law, DOWN, buff=0.35)
        self.play(Write(law2), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(U, scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Outside the union equals intersect of outsides", font_size=22, color=GOLD).move_to(cap)
        self.play(ReplacementTransform(cap, fin), run_time=0.5)
        e += 0.5
        self.wseg(9, e)
        self.wait(0.5)
