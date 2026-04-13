from manim import *


class SkipCountHopsScene(Scene):
    D = [6.63, 6.6, 7.18, 6.0, 7.13, 7.13, 6.91, 5.71, 6.46, 5.81]

    def construct(self):
        d = self.D

        title = Text("Skip counting hops", font_size=42, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.5)
        self.wait(d[0] - 1.5)

        nl = NumberLine(
            x_range=[0, 24, 1],
            length=11,
            include_numbers=False,
            font_size=20,
            color=GRAY_B,
        ).shift(DOWN * 0.8)
        ticks = VGroup(*[Line(UP * 0.08, DOWN * 0.08, stroke_width=2, color=WHITE).move_to(nl.number_to_point(x)) for x in range(25)])
        self.play(Create(nl), Create(ticks), run_time=1.5)
        self.wait(d[1] - 1.5)

        hop2 = Text("Hop by twos: 2, 4, 6, 8, 10", font_size=28, color=YELLOW).to_edge(DOWN, buff=0.85)
        evens = VGroup(*[ticks[i] for i in [2, 4, 6, 8, 10]])
        dot = Dot(nl.number_to_point(0), color=RED, radius=0.11)
        self.play(FadeIn(hop2), GrowFromCenter(dot), Indicate(evens, scale_factor=1.25), run_time=1.5)
        self.wait(d[2] - 1.5)

        even_lbl = Text("Even landing spots!", font_size=26, color=PINK).next_to(hop2, UP, buff=0.25)
        self.play(FadeIn(even_lbl), Indicate(evens, scale_factor=1.2), run_time=1.5)
        self.wait(d[3] - 1.5)

        self.play(FadeOut(hop2), FadeOut(even_lbl), run_time=0.5)
        hop5 = Text("Hop by fives: 5, 10, 15, 20", font_size=28, color=GREEN).to_edge(DOWN, buff=0.85)
        fives = VGroup(*[ticks[i] for i in [5, 10, 15, 20]])
        self.play(FadeIn(hop5), Transform(dot, Dot(nl.number_to_point(5), color=GREEN, radius=0.11)), Indicate(fives, scale_factor=1.25), run_time=1.5)
        self.wait(d[4] - 1.5)

        nick = Text("Like nickels: 0, 5, 10, 15...", font_size=26, color=TEAL).to_edge(DOWN, buff=0.85)
        self.play(ReplacementTransform(hop5, nick), Indicate(VGroup(ticks[0], *fives), scale_factor=1.15), run_time=1.5)
        self.wait(d[5] - 1.5)

        self.play(FadeOut(nick), run_time=0.5)
        hop10 = Text("Hop by tens: 10, 20", font_size=30, color=ORANGE).to_edge(DOWN, buff=0.85)
        tens_marks = VGroup(ticks[10], ticks[20])
        self.play(FadeIn(hop10), Transform(dot, Dot(nl.number_to_point(10), color=ORANGE, radius=0.11)), Indicate(tens_marks, scale_factor=1.3), run_time=1.5)
        self.wait(d[6] - 1.5)

        rod = Text("Ten is one big tens step!", font_size=26, color=ORANGE).next_to(hop10, UP, buff=0.2)
        self.play(FadeIn(rod), Indicate(tens_marks, scale_factor=1.2), run_time=1.5)
        self.wait(d[7] - 1.5)

        idea = Text("Same jump size → easy pattern", font_size=28, color=BLUE_B).to_edge(DOWN, buff=0.85)
        self.play(FadeOut(hop10), FadeOut(rod), FadeIn(idea), Indicate(nl, scale_factor=1.02), run_time=1.5)
        self.wait(d[8] - 1.5)

        star = Text("Keep hopping 2, 5, and 10!", font_size=30, color=YELLOW)
        star.move_to(UP * 0.2)
        self.play(FadeIn(star), run_time=1.0)
        self.wait(d[9] - 2.0)
        self.play(FadeOut(VGroup(title, nl, ticks, dot, idea, star)), run_time=0.5)
        self.wait(0.5)
