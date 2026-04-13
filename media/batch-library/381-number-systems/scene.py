from manim import *


class OppositesZeroScene(Scene):
    D = [5.0, 5.9, 6.8, 7.25, 6.05, 5.75, 7.03, 5.3, 6.05, 5.0]

    def construct(self):
        d = self.D
        open_line = Text("The number line: zero at the center", font_size=32)
        self.play(Write(open_line), run_time=0.5)
        self.wait(d[0] - 0.5)

        self.play(FadeOut(open_line), run_time=0.5)
        nl = NumberLine(
            x_range=[-4, 4, 1],
            length=12,
            include_numbers=True,
            font_size=24,
        ).shift(DOWN * 0.4)
        self.play(Create(nl), run_time=0.5)
        self.wait(d[1] - 1.0)

        p3 = nl.n2p(3)
        m3 = nl.n2p(-3)
        dpos = Dot(p3, color=BLUE, radius=0.12)
        dneg = Dot(m3, color=RED, radius=0.12)
        tpos = MathTex("+3", font_size=36, color=BLUE).next_to(dpos, UP, buff=0.2)
        tneg = MathTex("-3", font_size=36, color=RED).next_to(dneg, UP, buff=0.2)
        self.play(FadeIn(dpos), FadeIn(dneg), Write(tpos), Write(tneg), run_time=0.5)
        self.wait(d[2] - 0.5)

        a1 = Arrow(nl.n2p(0), p3, buff=0.08, color=BLUE)
        a2 = Arrow(nl.n2p(0), m3, buff=0.08, color=RED)
        self.play(GrowFromCenter(a1), GrowFromCenter(a2), run_time=0.5)
        self.wait(d[3] - 0.5)

        self.play(FadeOut(a1), FadeOut(a2), run_time=0.5)
        sumz = MathTex("3 + (-3) = 0", font_size=40).to_edge(UP)
        self.play(Write(sumz), run_time=0.5)
        self.wait(d[4] - 1.0)

        self.play(FadeOut(sumz), run_time=0.5)
        dbl = MathTex("-(-3) = 3", font_size=40, color=GREEN).to_edge(UP)
        self.play(Write(dbl), run_time=0.5)
        self.wait(d[5] - 1.0)

        self.play(FadeOut(dbl), run_time=0.5)
        axis = DashedLine(nl.n2p(0) + UP * 1.5, nl.n2p(0) + DOWN * 0.8, color=YELLOW)
        self.play(Create(axis), run_time=0.5)
        mir = Text("Mirror line at zero", font_size=28).to_edge(UP)
        self.play(Write(mir), Indicate(axis, scale_factor=1.02), run_time=0.5)
        self.wait(d[6] - 1.0)

        self.play(FadeOut(mir), run_time=0.5)
        nx = MathTex(r"-x \text{ is opposite of } x", font_size=34).to_edge(UP)
        self.play(Write(nx), run_time=0.5)
        self.wait(d[7] - 1.0)

        self.play(FadeOut(nx), run_time=0.5)
        sub = Text("Subtracting = adding the opposite", font_size=28)
        sub.to_edge(UP)
        self.play(Write(sub), run_time=0.5)
        self.wait(d[8] - 1.0)

        self.play(FadeOut(sub), FadeOut(axis), run_time=0.5)
        fin = Text("Same distance from 0, opposite direction", font_size=28)
        self.play(Write(fin), run_time=0.5)
        self.wait(d[9] - 1.0)

        self.play(
            FadeOut(fin), FadeOut(dpos), FadeOut(dneg), FadeOut(tpos), FadeOut(tneg), FadeOut(nl),
            run_time=0.5,
        )
        self.wait(0.5)
