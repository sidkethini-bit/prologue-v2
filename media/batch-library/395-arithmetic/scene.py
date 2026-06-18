from manim import *


class RatioTableScene(Scene):
    D = [6.11, 6.57, 7.21, 7.21, 6.75, 7.03, 6.66, 7.86, 6.66, 7.03]

    def construct(self):
        d = self.D

        t0 = Text("Ratio table: same proportion, row by row", font_size=30, color=BLUE)
        self.play(Write(t0), run_time=0.7)
        self.wait(d[0] - 0.7)

        self.play(FadeOut(t0), run_time=0.5)
        h1 = Text("A", font_size=32).move_to(LEFT * 1.2 + UP * 1.2)
        h2 = Text("B", font_size=32).move_to(RIGHT * 1.2 + UP * 1.2)
        r1a = Text("2", font_size=34).move_to(LEFT * 1.2 + UP * 0.35)
        r1b = Text("5", font_size=34).move_to(RIGHT * 1.2 + UP * 0.35)
        line1 = Line(LEFT * 2 + UP * 0.75, RIGHT * 2 + UP * 0.75)
        line2 = Line(LEFT * 2 + DOWN * 0.05, RIGHT * 2 + DOWN * 0.05)
        linev = Line(UP * 1.55 + LEFT * 0.05, DOWN * 1.0 + LEFT * 0.05)
        self.play(Write(h1), Write(h2), Create(line1), Create(line2), Create(linev), Write(r1a), Write(r1b), run_time=0.85)
        self.wait(d[1] - 0.85 - 0.5)

        r2a = Text("4", font_size=34).move_to(LEFT * 1.2 + DOWN * 0.75)
        r2b = Text("10", font_size=34).move_to(RIGHT * 1.2 + DOWN * 0.75)
        self.play(Write(r2a), Write(r2b), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.5)

        ar = Arrow(UP * 0.1, DOWN * 0.45, buff=0.1, color=YELLOW).shift(RIGHT * 2.5)
        at = Text("×2", font_size=26, color=YELLOW).next_to(ar, RIGHT, buff=0.1)
        self.play(GrowFromCenter(ar), FadeIn(at), run_time=0.6)
        self.wait(d[3] - 0.6 - 0.5)

        self.play(FadeOut(ar), FadeOut(at), run_time=0.5)
        ar2 = Arrow(LEFT * 0.35 + UP * 0.15, LEFT * 0.35 + DOWN * 0.55, buff=0.05, color=TEAL)
        t2 = Text("same factor both columns", font_size=24).next_to(ar2, LEFT, buff=0.15)
        self.play(Create(ar2), FadeIn(t2), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.5)

        self.play(FadeOut(ar2), FadeOut(t2), run_time=0.5)
        r3a = Text("6", font_size=34).move_to(LEFT * 1.2 + DOWN * 1.85)
        r3b = Text("15", font_size=34).move_to(RIGHT * 1.2 + DOWN * 1.85)
        line3 = Line(LEFT * 2 + DOWN * 1.35, RIGHT * 2 + DOWN * 1.35)
        self.play(Create(line3), Write(r3a), Write(r3b), run_time=0.7)
        self.wait(d[5] - 0.7 - 0.5)

        self.play(FadeOut(h1), FadeOut(h2), run_time=0.45)
        use = Text("Recipes · maps · unit prices", font_size=28).to_edge(UP)
        self.play(Write(use), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.45)

        self.play(FadeOut(use), run_time=0.45)
        pat = Text("Double both \u2192 same ratio", font_size=28, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(Write(pat), run_time=0.6)
        self.wait(d[7] - 0.6 - 0.45)

        self.play(FadeOut(pat), run_time=0.45)
        key = Text("Pick a scale factor for empty cells", font_size=28, color=GOLD).to_edge(DOWN, buff=0.5)
        self.play(Write(key), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.45)

        self.play(FadeOut(key), run_time=0.5)
        fin = Text("Table + arrows = proportion story", font_size=28).to_edge(DOWN, buff=0.5)
        self.play(Write(fin), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5 - 0.55 - 0.5)

        self.play(
            FadeOut(fin), FadeOut(r1a), FadeOut(r1b), FadeOut(r2a), FadeOut(r2b),
            FadeOut(r3a), FadeOut(r3b), FadeOut(line1), FadeOut(line2), FadeOut(line3), FadeOut(linev),
            run_time=0.55,
        )
        self.wait(0.5)
