from manim import *


class StrongInductionScene(Scene):
    D = [6.264, 5.904, 5.592, 5.76, 6.504, 5.376, 6.192, 5.568, 5.568, 4.804]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Strong induction", font_size=38, color=BLUE).to_edge(UP, buff=0.12)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        nl = NumberLine(x_range=[0, 6, 1], length=5.5, include_numbers=True, font_size=24).shift(UP * 0.35)
        self.play(Create(nl), run_time=0.55)
        e += 0.55
        self.wseg(1, e)

        e = 0.0
        block = Rectangle(width=3.8, height=0.55, color=TEAL, stroke_width=2).move_to(nl.n2p(2) + UP * 0.45)
        self.play(Create(block), run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        hyp = Text("Assume true for all k < n", font_size=26, color=YELLOW).shift(DOWN * 0.85)
        self.play(FadeIn(hyp), run_time=0.55)
        e += 0.55
        self.wseg(3, e)

        e = 0.0
        ar = Arrow(block.get_right(), nl.n2p(4) + UP * 0.2, buff=0.1, color=GREEN, stroke_width=4)
        self.play(GrowFromCenter(ar), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        step = Text("Prove case n using any smaller cases", font_size=24, color=WHITE).shift(DOWN * 1.55)
        self.play(FadeIn(step), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        self.play(Indicate(block, scale_factor=1.05), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        self.play(Indicate(ar, scale_factor=1.05), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        cmp = Text("Stronger hypothesis than single predecessor", font_size=22, color=ORANGE).move_to(hyp)
        self.play(ReplacementTransform(hyp, cmp), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Recurrences often need the whole prior block", font_size=22, color=GOLD).move_to(step)
        self.play(ReplacementTransform(step, fin), run_time=0.5)
        e += 0.5
        self.wseg(9, e)
        self.wait(0.5)
