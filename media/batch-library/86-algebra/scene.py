from manim import *


class PolyEndBehavior86Scene(Scene):
    D = [7.47, 6.87, 7.25, 6.58, 7.25, 6.79, 7.18, 6.67, 6.82, 7.11]

    def construct(self):
        d = self.D

        t0 = Text("Polynomial end behavior", font_size=40, weight=BOLD).to_edge(UP)
        self.play(Write(t0), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(t0.animate.scale(0.65).to_edge(UP), run_time=0.65)
        lead = MathTex(r"\text{Leading term } a_n x^n", font_size=36).shift(UP * 1.2)
        self.play(Write(lead), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65)

        self.play(FadeOut(lead), run_time=0.5)
        axes = Axes(
            x_range=[-2.2, 2.2, 1],
            y_range=[-3, 3, 1],
            x_length=6.0,
            y_length=3.4,
            axis_config={"include_numbers": True, "font_size": 20},
        ).shift(DOWN * 0.25)
        g_odd_p = axes.plot(lambda x: x**3, x_range=[-1.65, 1.65], color=BLUE)
        lbl = MathTex(r"n \text{ odd},\ a>0", font_size=32, color=BLUE).to_edge(DOWN)
        self.play(Create(axes), run_time=0.65)
        self.play(Create(g_odd_p), run_time=0.65)
        self.play(Write(lbl), run_time=0.65)
        self.wait(d[2] - 0.65 * 3 - 0.5)

        self.play(FadeOut(lbl), run_time=0.5)
        g_odd_n = axes.plot(lambda x: -(x**3), x_range=[-1.65, 1.65], color=ORANGE)
        self.play(ReplacementTransform(g_odd_p, g_odd_n), run_time=0.65)
        lb2 = MathTex(r"n \text{ odd},\ a<0", font_size=32, color=ORANGE).to_edge(DOWN)
        self.play(Write(lb2), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(lb2), run_time=0.5)
        g_even_p = axes.plot(lambda x: x**2, x_range=[-1.85, 1.85], color=GREEN)
        self.play(ReplacementTransform(g_odd_n, g_even_p), run_time=0.65)
        lb3 = MathTex(r"n \text{ even},\ a>0", font_size=32, color=GREEN).to_edge(DOWN)
        self.play(Write(lb3), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(lb3), run_time=0.5)
        g_even_n = axes.plot(lambda x: -(x**2), x_range=[-1.85, 1.85], color=RED)
        self.play(ReplacementTransform(g_even_p, g_even_n), run_time=0.65)
        lb4 = MathTex(r"n \text{ even},\ a<0", font_size=32, color=RED).to_edge(DOWN)
        self.play(Write(lb4), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(lb4), run_time=0.5)
        grp = VGroup(axes, g_even_n)
        self.play(grp.animate.scale(0.48).shift(UP * 0.15), run_time=0.65)
        zoom_txt = Text("Zoom out: wiggles shrink; leading term wins", font_size=26).to_edge(DOWN)
        self.play(FadeIn(zoom_txt), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(zoom_txt), run_time=0.5)
        g5 = axes.plot(lambda x: 0.35 * x**5, x_range=[-1.45, 1.45], color=PURPLE)
        self.play(ReplacementTransform(g_even_n, g5), run_time=0.65)
        cmp_txt = Text("Higher odd degree → steeper outer tails", font_size=26).to_edge(DOWN)
        self.play(Write(cmp_txt), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(cmp_txt), run_time=0.5)
        hint = Text("Read degree & sign of a first when sketching", font_size=28).shift(DOWN * 1.25)
        self.play(Write(hint), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(hint), FadeOut(grp), FadeOut(t0), run_time=0.5)
        sumy = Text("End behavior = far-left & far-right trend", font_size=32, color=YELLOW)
        self.play(FadeIn(sumy), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(FadeOut(sumy), run_time=0.5)
        self.wait(0.5)
