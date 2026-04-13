from manim import *


class RecurrenceRelationsScene(Scene):
    D = [6.048, 5.64, 5.28, 6.024, 5.832, 6.72, 5.832, 5.568, 4.872, 5.092]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Recurrence relations", font_size=38, color=BLUE).to_edge(UP, buff=0.15)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        rule = MathTex("F_n", "=", "F_{n-1}", "+", "F_{n-2}", font_size=40).shift(UP * 0.9)
        self.play(Write(rule), run_time=0.55)
        e += 0.55
        self.wseg(1, e)

        e = 0.0
        seeds = MathTex("F_0=0,", "F_1=1", font_size=32, color=TEAL).next_to(rule, DOWN, buff=0.4)
        self.play(Write(seeds), run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        xs = [LEFT * 3.5 + RIGHT * i * 1.15 for i in range(6)]
        vals = [0, 1, 1, 2, 3, 5]
        nodes = VGroup()
        for i, (x, v) in enumerate(zip(xs, vals)):
            t = MathTex(str(v), font_size=36, color=YELLOW).shift(x + DOWN * 0.35)
            nodes.add(t)
        self.play(*[FadeIn(n) for n in nodes], run_time=0.55)
        e += 0.55
        self.wseg(3, e)

        e = 0.0
        ars = VGroup()
        for i in range(2, 6):
            a1 = Arrow(nodes[i - 2].get_top(), nodes[i].get_bottom(), buff=0.12, color=GREEN, stroke_width=3)
            a2 = Arrow(nodes[i - 1].get_top(), nodes[i].get_bottom(), buff=0.12, color=BLUE, stroke_width=3)
            ars.add(a1, a2)
        self.play(*[GrowFromCenter(a) for a in ars[:2]], run_time=0.55)
        self.play(*[GrowFromCenter(a) for a in ars[2:4]], run_time=0.55)
        self.play(*[GrowFromCenter(a) for a in ars[4:]], run_time=0.55)
        e += 1.65
        self.wseg(4, e)

        e = 0.0
        self.play(Indicate(rule, scale_factor=1.04), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        cap = Text("Each term pulls from prior values", font_size=26, color=WHITE).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(cap), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        self.play(Indicate(nodes[-1], scale_factor=1.2), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(ars, scale_factor=1.02), run_time=0.5)
        e += 0.5
        self.wseg(8, e)

        e = 0.0
        fin = Text("Local rule, global sequence", font_size=28, color=GOLD).move_to(cap)
        self.play(ReplacementTransform(cap, fin), run_time=0.5)
        e += 0.5
        self.wseg(9, e)
        self.wait(0.5)
