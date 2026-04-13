from manim import *


class PerpendicularLinesScene(Scene):
    D = [5.95, 7.78, 7.03, 6.58, 7.13, 6.96, 6.75, 6.63, 6.43, 5.62]

    def construct(self):
        d = self.D
        fs = 32
        o = ORIGIN + DOWN * 0.2

        title = Text("Perpendicular Lines", font_size=40, color=GOLD)
        self.play(Write(title), run_time=0.6)
        self.wait(d[0] - 0.6)

        self.play(title.animate.scale(0.5).to_edge(UP), run_time=0.55)

        h = Line(LEFT * 3.5, RIGHT * 3.5, color=BLUE).move_to(o)
        v = Line(DOWN * 2.2, UP * 2.2, color=GREEN).move_to(o)
        self.play(Create(h), run_time=0.55)
        self.play(Create(v), run_time=0.55)
        t1 = Text("Meet at 90°", font_size=fs, color=YELLOW).next_to(title, DOWN, buff=0.35)
        self.play(Write(t1), run_time=0.55)
        self.wait(d[1] - 0.55 - 0.55 - 0.55 - 0.55)

        t2 = Text("A right angle — like a square corner", font_size=30, color=WHITE).to_edge(DOWN, buff=0.4)
        self.play(Write(t2), run_time=0.6)
        self.wait(d[2] - 0.6)

        self.play(FadeOut(t2), run_time=0.5)
        box = Polygon(o, o + RIGHT * 0.35, o + RIGHT * 0.35 + UP * 0.35, o + UP * 0.35, color=YELLOW, fill_opacity=0.25, stroke_width=2)
        t3 = Text("Square marker = right angle", font_size=fs, color=YELLOW).next_to(title, DOWN, buff=0.3)
        self.play(FadeOut(t1), Write(t3), Create(box), run_time=0.75)
        self.wait(d[3] - 0.5 - 0.75)

        t4 = Text("Easier to spot than a tiny arc", font_size=28, color=GRAY).to_edge(DOWN, buff=0.4)
        self.play(Write(t4), run_time=0.55)
        self.wait(d[4] - 0.55)

        self.play(FadeOut(t4), run_time=0.5)
        t5 = Text("Four 90° angles around the crossing", font_size=28, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(t5), run_time=0.6)
        self.wait(d[5] - 0.5 - 0.6)

        self.play(FadeOut(t5), run_time=0.5)
        t6 = Text("Tools and drawings use the same square cue", font_size=28, color=BLUE).to_edge(DOWN, buff=0.35)
        self.play(Write(t6), run_time=0.6)
        self.wait(d[6] - 0.5 - 0.6)

        self.play(FadeOut(t6), run_time=0.5)
        t7 = Text("Perpendicular = not parallel; maximal spread", font_size=28, color=GREEN).to_edge(DOWN, buff=0.35)
        self.play(Write(t7), run_time=0.6)
        self.wait(d[7] - 0.5 - 0.6)

        self.play(FadeOut(t7), run_time=0.5)
        t8 = Text("Square marker → quick proof of 90°", font_size=28, color=GOLD).to_edge(DOWN, buff=0.35)
        self.play(Write(t8), run_time=0.6)
        self.wait(d[8] - 0.5 - 0.6)

        self.play(FadeOut(t8), run_time=0.5)
        t9 = Text("Look for the box: perpendicular, ninety degrees", font_size=28, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(Write(t9), run_time=0.6)
        self.wait(d[9] - 0.5 - 0.6)

        self.play(
            FadeOut(t9),
            FadeOut(t3),
            FadeOut(box),
            FadeOut(h),
            FadeOut(v),
            FadeOut(title),
            run_time=0.5,
        )
        self.wait(0.5)
