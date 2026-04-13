from manim import *


class ParabolaLocus98Scene(Scene):
    D = [7.44, 7.27, 7.73, 7.42, 7.73, 7.03, 7.83, 7.44, 7.99, 8.55]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-1.5, 3, 1],
            x_length=6.5,
            y_length=4.2,
            axis_config={"include_numbers": True, "font_size": 24},
        ).shift(DOWN * 0.2)

        # x^2 = 4y => y = x^2/4, focus (0,1), directrix y = -1
        par = axes.plot(lambda x: x**2 / 4, x_range=[-2.65, 2.65], color=BLUE)
        focus = Dot(axes.c2p(0, 1), color=YELLOW)
        fl = MathTex("F", font_size=32, color=YELLOW).next_to(focus, UR, buff=0.08)
        dir_y = axes.c2p(0, -1)[1]
        directrix = DashedLine(axes.c2p(-3, -1), axes.c2p(3, -1), color=RED)
        dl = Text("directrix", font_size=26, color=RED).next_to(directrix, DOWN, buff=0.15)

        t0 = Text("Parabola as a locus", font_size=40, weight=BOLD, color=GOLD).to_edge(UP)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.5).to_edge(UP), run_time=0.5)
        self.play(Create(axes), run_time=0.65)
        self.wait(d[1] - 0.5 - 0.65)

        self.play(Create(directrix), Write(dl), run_time=0.65)
        self.wait(d[2] - 0.65)

        self.play(FadeIn(focus), Write(fl), run_time=0.65)
        self.wait(d[3] - 0.65)

        self.play(Create(par), run_time=0.65)
        self.wait(d[4] - 0.65)

        pt = Dot(axes.c2p(1.6, 1.6**2 / 4), color=GREEN)
        self.play(FadeIn(pt), run_time=0.65)
        foot = Dot(axes.c2p(1.6, -1), color=GRAY)
        vline = DashedLine(axes.c2p(1.6, -1), axes.c2p(1.6, 1.6**2 / 4), color=GRAY)
        self.play(FadeIn(foot), Create(vline), run_time=0.65)
        self.wait(d[5] - 0.65 * 2)

        self.play(Indicate(pt, scale_factor=1.3), run_time=0.65)
        self.wait(d[6] - 0.65)

        d1 = DashedLine(pt.get_center(), focus.get_center(), color=YELLOW)
        d2 = DashedLine(pt.get_center(), foot.get_center(), color=GRAY)
        self.play(Create(d1), Create(d2), run_time=0.65)
        self.wait(d[7] - 0.65)

        eq = Text("distance to focus = distance to line", font_size=28).to_edge(DOWN)
        self.play(FadeIn(eq), run_time=0.65)
        self.wait(d[8] - 0.65)

        self.play(FadeOut(eq), FadeOut(d1), FadeOut(d2), FadeOut(vline), FadeOut(foot), FadeOut(pt), run_time=0.5)
        fin = Text("Equal distances define every point on the parabola", font_size=26, color=GREEN).to_edge(DOWN)
        self.play(FadeIn(fin), run_time=0.65)
        self.wait(d[9] - 1.65)
        self.play(FadeOut(fin), FadeOut(t0), FadeOut(axes), FadeOut(par), FadeOut(focus), FadeOut(fl), FadeOut(directrix), FadeOut(dl), run_time=0.5)
        self.wait(0.5)
