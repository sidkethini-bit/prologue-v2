from manim import *


class StemLeafPlotScene(Scene):
    D = [7.97, 7.83, 9.65, 9.15, 9.31, 8.93, 9.67, 7.83, 8.50, 8.14]

    def construct(self):
        d = self.D

        t0 = Text("Stem-and-leaf plots", font_size=40, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(max(0.01, d[0] - 0.65))

        self.play(FadeOut(t0), run_time=0.5)
        stem_lbl = Text("Stem (leading digits)", font_size=28, color=GREEN).shift(LEFT * 2.2 + UP * 1.2)
        self.play(FadeIn(stem_lbl), run_time=0.65)
        self.wait(max(0.01, d[1] - 0.65 - 0.5))

        self.play(FadeOut(stem_lbl), run_time=0.5)
        leaf_lbl = Text("Leaf (last digit) → one value each", font_size=26, color=YELLOW).to_edge(UP)
        line = DashedLine(UP * 0.8 + LEFT * 0.15, DOWN * 1.8 + LEFT * 0.15, color=WHITE)
        self.play(FadeIn(leaf_lbl), Create(line), run_time=0.75)
        self.wait(max(0.01, d[2] - 0.75 - 0.5))

        self.play(FadeOut(leaf_lbl), run_time=0.5)
        ordt = Text("Order leaves smallest → largest", font_size=26, color=TEAL).to_edge(UP)
        self.play(FadeIn(ordt), run_time=0.65)
        self.wait(max(0.01, d[3] - 0.65 - 0.5))

        self.play(FadeOut(ordt), run_time=0.5)
        row5 = Text("5  |  3 7 9", font_size=36, color=WHITE).shift(LEFT * 0.2)
        ex = MathTex(r"53,\,57,\,59", font_size=36, color=GOLD).next_to(row5, DOWN, buff=0.45)
        self.play(Write(row5), run_time=0.65)
        self.play(FadeIn(ex), run_time=0.55)
        self.wait(max(0.01, d[4] - 0.65 - 0.55 - 0.5))

        self.play(FadeOut(ex), FadeOut(row5), run_time=0.5)
        best = Text("Best when many values share stems", font_size=28, color=BLUE_B).to_edge(UP)
        self.play(FadeIn(best), run_time=0.65)
        self.wait(max(0.01, d[5] - 0.65 - 0.5))

        self.play(FadeOut(best), run_time=0.5)
        rec = Text("You can recover every original number", font_size=28, color=GREEN).to_edge(UP)
        self.play(FadeIn(rec), run_time=0.65)
        self.wait(max(0.01, d[6] - 0.65 - 0.5))

        self.play(FadeOut(rec), run_time=0.5)
        bb = Text("Back-to-back: compare two groups", font_size=26, color=MAROON).to_edge(UP)
        self.play(FadeIn(bb), run_time=0.65)
        self.wait(max(0.01, d[7] - 0.65 - 0.5))

        self.play(FadeOut(bb), run_time=0.5)
        ch = Text("Pick stem size to match the lesson", font_size=28, color=ORANGE).to_edge(UP)
        self.play(FadeIn(ch), run_time=0.65)
        self.wait(max(0.01, d[8] - 0.65 - 0.5))

        self.play(FadeOut(ch), FadeOut(line), run_time=0.5)
        fin = Text("Stem left, leaf right, read across", font_size=32, color=PURPLE_A)
        self.play(Write(fin), run_time=0.65)
        self.wait(max(0.01, d[9] - 0.65 - 0.5 - 0.55 - 0.5))

        self.play(FadeOut(fin), run_time=0.55)
        self.wait(0.5)
