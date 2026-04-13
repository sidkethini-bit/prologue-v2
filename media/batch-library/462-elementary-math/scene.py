from manim import *


class DivisionGroupingScene(Scene):
    D = [5.11, 6.12, 4.71, 5.59, 5.26, 4.68, 4.49, 4.87, 5.86, 4.08]

    def construct(self):
        d = self.D
        title = Text("Division: make equal groups!", font_size=40, color=TEAL)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.48).to_edge(UP), run_time=0.55)
        prob = MathTex(r"12 \div 3 = ?", font_size=48, color=YELLOW).next_to(title, DOWN, buff=0.12)
        self.play(Write(prob), run_time=0.85)
        self.wait(d[1] - 0.55 - 0.85)

        dots = VGroup(*[Dot(radius=0.13, color=BLUE_C) for _ in range(12)])
        dots.arrange(RIGHT, buff=0.22).shift(DOWN * 0.2)
        self.play(FadeIn(dots), run_time=0.75)
        self.wait(d[2] - 0.75)

        g1 = VGroup(*dots[0:3])
        r1 = SurroundingRectangle(g1, color=GREEN, corner_radius=0.08, buff=0.12)
        l1 = Text("Group 1", font_size=24, color=GREEN).next_to(r1, UP, buff=0.15)
        self.play(Create(r1), FadeIn(l1), run_time=0.85)
        self.wait(d[3] - 0.85)

        g2 = VGroup(*dots[3:6])
        r2 = SurroundingRectangle(g2, color=ORANGE, corner_radius=0.08, buff=0.12)
        l2 = Text("Group 2", font_size=24, color=ORANGE).next_to(r2, UP, buff=0.15)
        self.play(Create(r2), FadeIn(l2), run_time=0.85)
        self.wait(d[4] - 0.85)

        g3 = VGroup(*dots[6:9])
        r3 = SurroundingRectangle(g3, color=PURPLE, corner_radius=0.08, buff=0.12)
        l3 = Text("Group 3", font_size=24, color=PURPLE).next_to(r3, UP, buff=0.15)
        self.play(Create(r3), FadeIn(l3), run_time=0.85)
        self.wait(d[5] - 0.85)

        g4 = VGroup(*dots[9:12])
        r4 = SurroundingRectangle(g4, color=RED, corner_radius=0.08, buff=0.12)
        l4 = Text("Group 4", font_size=24, color=RED).next_to(r4, UP, buff=0.15)
        self.play(Create(r4), FadeIn(l4), run_time=0.85)
        self.wait(d[6] - 0.85)

        note = Text("No dots left over — every spot is grouped", font_size=28, color=GOLD).to_edge(DOWN)
        self.play(Write(note), run_time=0.85)
        self.wait(d[7] - 0.85)

        self.play(FadeOut(note), run_time=0.35)
        ans = MathTex(r"12 \div 3 = 4", font_size=44, color=GOLD).next_to(prob, DOWN, buff=0.45)
        cap = Text("Four groups of three", font_size=28, color=WHITE).next_to(ans, DOWN, buff=0.25)
        self.play(Write(ans), FadeIn(cap), run_time=1.0)
        self.wait(d[8] - 0.35 - 1.0)

        fin = Text("That is grouping division!", font_size=32, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(fin), run_time=0.65)
        self.wait(d[9] - 0.65)

        self.play(
            FadeOut(fin),
            FadeOut(cap),
            FadeOut(ans),
            FadeOut(prob),
            FadeOut(title),
            FadeOut(dots),
            FadeOut(r1),
            FadeOut(r2),
            FadeOut(r3),
            FadeOut(r4),
            FadeOut(l1),
            FadeOut(l2),
            FadeOut(l3),
            FadeOut(l4),
            run_time=0.5,
        )
        self.wait(0.5)
