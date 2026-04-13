from manim import *


class IterativeProcessScene(Scene):
    D = [5.15, 5.83, 4.4, 5.15, 5.3, 4.4, 5.38, 5.6, 5.6, 5.6]

    def construct(self):
        d = self.D
        t = Text("Iterative processes", font_size=46, color=BLUE)
        self.play(Write(t), run_time=1.35)
        self.wait(d[0] - 1.35)

        self.play(t.animate.to_edge(UP).scale(0.7), run_time=0.45)
        rule = MathTex(r"x \mapsto \frac{x}{2}+1", font_size=44)
        rule.next_to(t, DOWN, buff=0.5)
        self.play(Write(rule), run_time=0.95)
        self.wait(d[1] - 0.95 - 0.45)

        self.play(FadeOut(rule), run_time=0.25)
        it = Text("Each application = one iteration", font_size=32)
        self.play(Write(it), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.25)

        self.play(FadeOut(it), run_time=0.25)
        nl = NumberLine(x_range=[0, 4, 1], length=6, include_numbers=True)
        nl.shift(DOWN * 0.3)
        self.play(Create(nl), run_time=0.75)
        self.wait(d[3] - 0.75 - 0.25)

        pts = [2.0, 2.5, 2.25, 2.125]
        dots = []
        for p in pts:
            d0 = Dot(nl.n2p(p), color=YELLOW)
            dots.append(d0)
        self.play(GrowFromCenter(dots[0]), run_time=0.35)
        self.play(GrowFromCenter(dots[1]), run_time=0.35)
        self.play(GrowFromCenter(dots[2]), run_time=0.35)
        self.play(GrowFromCenter(dots[3]), run_time=0.35)
        cv = Text("Converging toward 2", font_size=28, color=GREEN).to_edge(DOWN)
        self.play(Write(cv), run_time=0.45)
        self.wait(d[4] - 0.45 - 1.4)

        self.play(FadeOut(cv), *[FadeOut(dt) for dt in dots], FadeOut(nl), run_time=0.4)
        nl2 = NumberLine(x_range=[0, 8, 2], length=6)
        nl2.shift(DOWN * 0.3)
        self.play(Create(nl2), run_time=0.55)
        divdots = [Dot(nl2.n2p(v), color=RED) for v in [1, 2, 4, 8]]
        self.play(GrowFromCenter(divdots[0]), run_time=0.25)
        self.play(GrowFromCenter(divdots[1]), run_time=0.25)
        self.play(GrowFromCenter(divdots[2]), run_time=0.25)
        self.play(GrowFromCenter(divdots[3]), run_time=0.25)
        dv = Text("Diverging — values grow", font_size=28, color=RED).to_edge(DOWN)
        self.play(Write(dv), run_time=0.45)
        self.wait(d[5] - 0.45 - 1.95)

        self.play(FadeOut(dv), *[FadeOut(dt) for dt in divdots], FadeOut(nl2), run_time=0.35)
        loop = Text("Orbit on a line: each dot is the next output", font_size=28)
        self.play(Write(loop), run_time=0.75)
        self.wait(d[6] - 0.75 - 0.35)

        self.play(FadeOut(loop), run_time=0.3)
        both = Text("Same rule: different starting points, different fate", font_size=28)
        self.play(Write(both), run_time=0.85)
        self.wait(d[7] - 0.85 - 0.3)

        self.play(FadeOut(both), run_time=0.3)
        apps = Text("Sequences, Newton-style methods, models of change", font_size=28)
        self.play(Write(apps), run_time=0.85)
        self.wait(d[8] - 0.85 - 0.3)

        self.play(FadeOut(apps), FadeOut(t), run_time=0.35)
        last = Text("Iteration shows convergence or divergence", font_size=34, color=BLUE)
        self.play(Write(last), run_time=0.85)
        self.wait(d[9] - 0.85 - 0.35)

        self.play(FadeOut(last), run_time=0.35)
        self.wait(0.5)
