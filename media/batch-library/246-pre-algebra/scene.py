from manim import *


class DiceProbabilityScene(Scene):
    D = [9.91, 11.38, 9.77, 9.60, 10.63, 8.86, 10.35, 8.52, 8.86, 8.64]

    def construct(self):
        d = self.D

        def die_face(n, scale=1.0):
            sq = Square(side_length=1.1 * scale, color=WHITE, stroke_width=3)
            pts = []
            if n in (1, 3, 5):
                pts.append(ORIGIN)
            if n in (2, 3, 4, 5, 6):
                pts.extend([UL * 0.28 * scale, DR * 0.28 * scale])
            if n in (4, 5, 6):
                pts.extend([UR * 0.28 * scale, DL * 0.28 * scale])
            if n == 6:
                pts.extend([LEFT * 0.28 * scale, RIGHT * 0.28 * scale])
            dg = VGroup(sq, *[Dot(p, radius=0.07 * scale, color=YELLOW) for p in pts])
            return dg

        t0 = Text("Dice & equally likely outcomes", font_size=34, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(max(0.01, d[0] - 0.65))

        self.play(FadeOut(t0), run_time=0.5)
        d6 = die_face(6).shift(LEFT * 1.8)
        d1 = die_face(1).shift(RIGHT * 1.8)
        lab = Text("Sample space: six faces", font_size=28, color=YELLOW).to_edge(UP)
        self.play(FadeIn(lab), FadeIn(d6), FadeIn(d1), run_time=0.75)
        self.wait(max(0.01, d[1] - 0.75 - 0.5))

        self.play(FadeOut(lab), run_time=0.5)
        ev = Text("Event: e.g. roll an even number", font_size=28, color=GREEN).to_edge(UP)
        self.play(FadeIn(ev), run_time=0.65)
        self.wait(max(0.01, d[2] - 0.65 - 0.5))

        self.play(FadeOut(ev), run_time=0.5)
        form = MathTex(r"P=\frac{\text{favorable}}{\text{total}}", font_size=38, color=GOLD).shift(UP * 0.3)
        self.play(Write(form), run_time=0.75)
        self.wait(max(0.01, d[3] - 0.75 - 0.5))

        self.play(FadeOut(form), FadeOut(d6), FadeOut(d1), run_time=0.5)
        row = VGroup(die_face(2), die_face(4), die_face(6)).arrange(RIGHT, buff=0.45).shift(UP * 0.2)
        self.play(FadeIn(row), run_time=0.65)
        self.wait(max(0.01, d[4] - 0.65 - 0.5))

        self.play(FadeOut(row), run_time=0.5)
        eq = MathTex(r"\frac{3}{6}=\frac{1}{2}", font_size=44, color=TEAL)
        self.play(Write(eq), run_time=0.65)
        self.wait(max(0.01, d[5] - 0.65 - 0.5))

        self.play(FadeOut(eq), run_time=0.5)
        two = Text("Two dice: more outcomes — count carefully", font_size=26, color=ORANGE).to_edge(UP)
        pair = VGroup(die_face(3, 0.85), die_face(4, 0.85)).arrange(RIGHT, buff=0.35)
        self.play(FadeIn(two), FadeIn(pair), run_time=0.75)
        self.wait(max(0.01, d[6] - 0.75 - 0.5))

        self.play(FadeOut(two), FadeOut(pair), run_time=0.5)
        fair = Text("Same formula if every outcome is equally likely", font_size=26, color=BLUE_B).to_edge(UP)
        self.play(FadeIn(fair), run_time=0.65)
        self.wait(max(0.01, d[7] - 0.65 - 0.5))

        self.play(FadeOut(fair), run_time=0.5)
        bias = Text("Unfair die? Counting alone may not be enough", font_size=26, color=RED).to_edge(UP)
        self.play(FadeIn(bias), run_time=0.65)
        self.wait(max(0.01, d[8] - 0.65 - 0.5))

        self.play(FadeOut(bias), run_time=0.5)
        fin = Text("Favorable ÷ total (equally likely)", font_size=32, color=PURPLE_A)
        self.play(Write(fin), run_time=0.65)
        self.wait(max(0.01, d[9] - 0.65 - 0.5 - 0.55 - 0.5))

        self.play(FadeOut(fin), run_time=0.55)
        self.wait(0.5)
