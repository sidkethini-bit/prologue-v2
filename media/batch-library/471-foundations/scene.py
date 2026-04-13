from manim import *


class InductionStaircaseScene(Scene):
    D = [5.3, 4.55, 5.75, 5.3, 4.55, 5.08, 4.92, 4.85, 6.2, 5.45]

    def construct(self):
        d = self.D
        title = Text("Induction as a staircase", font_size=44, color=BLUE)
        self.play(Write(title), run_time=1.4)
        self.wait(d[0] - 1.4)

        self.play(title.animate.to_edge(UP).scale(0.75), run_time=0.45)
        steps = VGroup()
        for i in range(4):
            r = Rectangle(width=1.8, height=0.45, color=WHITE, fill_opacity=0.15)
            r.shift(LEFT * 2 + UP * (i * 0.5 - 0.3))
            lab = Text(str(i + 1), font_size=26).move_to(r.get_center() + RIGHT * 0.55)
            steps.add(VGroup(r, lab))
        self.play(*[FadeIn(s, shift=UP * 0.2) for s in steps], run_time=0.85)
        base = Text("Base: reach step 1", font_size=28, color=YELLOW).to_edge(DOWN)
        self.play(Write(base), run_time=0.55)
        self.wait(d[1] - 0.55 - 0.85 - 0.45)

        self.play(FadeOut(base), run_time=0.2)
        arr = Arrow(steps[0].get_center() + UP * 0.35, steps[1].get_center() + DOWN * 0.2, buff=0.1, color=GREEN)
        arr2 = Arrow(steps[1].get_center() + UP * 0.35, steps[2].get_center() + DOWN * 0.2, buff=0.1, color=GREEN)
        ind = Text("Inductive step: k to k+1", font_size=28).to_edge(DOWN)
        self.play(Create(arr), Create(arr2), Write(ind), run_time=0.85)
        self.wait(d[2] - 0.85 - 0.2)

        self.play(FadeOut(ind), run_time=0.2)
        alln = Text("Then every rung n is reachable", font_size=30, color=GREEN)
        alln.to_edge(DOWN)
        self.play(Write(alln), run_time=0.7)
        self.wait(d[3] - 0.7 - 0.2)

        self.play(FadeOut(alln), run_time=0.2)
        r0 = SurroundingRectangle(steps[0], color=YELLOW, buff=0.05)
        self.play(Create(r0), run_time=0.45)
        self.wait(d[4] - 0.45 - 0.2)

        r1 = SurroundingRectangle(steps[1], color=YELLOW, buff=0.05)
        self.play(ReplacementTransform(r0, r1), run_time=0.4)
        self.wait(d[5] - 0.4 - 0.2)

        self.play(FadeOut(r1), run_time=0.2)
        note = Text("Two parts replace infinitely many checks", font_size=28).to_edge(DOWN)
        self.play(Write(note), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.55)

        self.play(FadeOut(note), run_time=0.2)
        solid = Text("Each step rests on the one below", font_size=28)
        solid.to_edge(DOWN)
        self.play(Write(solid), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.2)

        self.play(FadeOut(solid), run_time=0.2)
        powr = Text("Standard tool for ∀ natural numbers n, …", font_size=28)
        powr.to_edge(DOWN)
        self.play(Write(powr), run_time=0.95)
        self.wait(d[8] - 0.95 - 0.2)

        self.play(FadeOut(powr), FadeOut(arr), FadeOut(arr2), FadeOut(title), run_time=0.4)
        for s in steps:
            self.play(Indicate(s, scale_factor=1.05), run_time=0.35)
        fin = Text("Staircase intuition for induction", font_size=36, color=BLUE)
        self.play(Write(fin), run_time=0.75)
        self.wait(d[9] - 0.4 - 1.4 - 0.75)

        self.play(FadeOut(fin), *[FadeOut(s) for s in steps], run_time=0.4)
        self.wait(0.5)
