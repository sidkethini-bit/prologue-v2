from manim import *


class EvenOddSymmetryScene(Scene):
    D = [6.65, 6.57, 5.6, 6.5, 5.82, 7.85, 5.15, 6.2, 5.9, 6.95]

    def construct(self):
        d = self.D
        fs = 30

        h = Text("Even vs odd symmetry", font_size=fs + 6)
        self.play(Write(h), run_time=0.7)
        self.wait(d[0] - 0.7)

        self.play(FadeOut(h), run_time=0.55)
        e_def = MathTex(r"f(-x) = f(x)", font_size=fs + 14).shift(UP * 1.2)
        self.play(Write(e_def), run_time=0.75)
        self.wait(d[1] - 0.75 - 0.55)

        self.play(e_def.animate.scale(0.7).to_edge(UP), run_time=0.65)
        ax_e = Axes(x_range=[-3, 3, 1], y_range=[-1, 4, 1], x_length=4.5, y_length=3).shift(DOWN * 0.4)
        g_e = ax_e.plot(lambda x: 0.35 * x**2, color=BLUE)
        self.play(Create(ax_e), run_time=0.65)
        self.play(Create(g_e), run_time=0.75)
        self.wait(d[2] - 0.65 - 0.75 - 0.55)

        d1 = Dot(ax_e.c2p(-1.5, 0.35 * 1.5**2), color=YELLOW)
        d2 = Dot(ax_e.c2p(1.5, 0.35 * 1.5**2), color=YELLOW)
        self.play(GrowFromCenter(d1), GrowFromCenter(d2), run_time=0.55)
        refl = Text("mirror across y-axis", font_size=22).next_to(ax_e, UP, buff=0.2)
        self.play(FadeIn(refl), run_time=0.55)
        self.play(Indicate(VGroup(d1, d2), color=YELLOW), run_time=0.65)
        self.wait(d[3] - 0.55 - 0.55 - 0.65 - 0.55)

        self.play(
            FadeOut(e_def),
            FadeOut(g_e),
            FadeOut(d1),
            FadeOut(d2),
            FadeOut(refl),
            FadeOut(ax_e),
            run_time=0.55,
        )
        o_def = MathTex(r"f(-x) = -f(x)", font_size=fs + 12).to_edge(UP)
        self.play(Write(o_def), run_time=0.75)
        self.wait(d[4] - 0.75 - 0.55)

        ax_o = Axes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=4.5, y_length=3.2).shift(DOWN * 0.35)
        g_o = ax_o.plot(lambda x: 0.25 * x**3, color=GREEN)
        self.play(Create(ax_o), run_time=0.65)
        self.play(Create(g_o), run_time=0.75)
        rot = Text("180° symmetry about the origin", font_size=24).to_edge(DOWN)
        self.play(FadeIn(rot), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.75 - 0.65 - 0.55)

        self.play(FadeOut(rot), run_time=0.55)
        p1 = Dot(ax_o.c2p(1.5, 0.25 * 1.5**3), color=YELLOW)
        p2 = Dot(ax_o.c2p(-1.5, 0.25 * (-1.5) ** 3), color=YELLOW)
        self.play(GrowFromCenter(p1), GrowFromCenter(p2), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.55)

        self.play(FadeOut(p1), FadeOut(p2), run_time=0.55)
        ev = Text("Even: reflect across the y-axis", font_size=28, color=BLUE)
        ev.to_edge(DOWN)
        self.play(FadeIn(ev), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.55)

        self.play(FadeOut(ev), run_time=0.55)
        od = Text("Odd: half-turn rotation about (0,0)", font_size=28, color=GREEN)
        od.to_edge(DOWN)
        self.play(FadeIn(od), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.55)

        self.play(FadeOut(od), FadeOut(o_def), FadeOut(ax_o), FadeOut(g_o), run_time=0.55)
        fin = Text("Spot even/odd symmetry to simplify work", font_size=28)
        self.play(Write(fin), run_time=0.75)
        self.wait(d[9] - 0.75 - 0.55)

        self.play(FadeOut(fin), run_time=0.55)
        self.wait(0.5)
