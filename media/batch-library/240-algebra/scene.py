from manim import *


class DirectInverseVariation240Scene(Scene):
    D = [7.85, 7.25, 7.33, 8.38, 7.55, 7.17, 8.0, 8.6, 7.33, 7.78]

    def construct(self):
        d = self.D

        t = Text("Direct & inverse variation", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(t), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(t.animate.scale(0.65).to_edge(UP), run_time=0.65)
        ax1 = Axes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=4.5,
            y_length=4.0,
            axis_config={"include_numbers": True, "font_size": 20},
        ).shift(LEFT * 2.0 + DOWN * 0.15)
        line = ax1.plot(lambda x: 1.1 * x, x_range=[-2.4, 2.4], color=BLUE)
        dlab = MathTex(r"y=kx", font_size=34).next_to(ax1, UP, buff=0.1)
        self.play(Create(ax1), run_time=0.65)
        self.play(Create(line), run_time=0.65)
        self.play(Write(dlab), run_time=0.65)
        self.wait(d[1] - 0.65 * 3 - 0.65)

        self.play(Indicate(line, scale_factor=1.05), run_time=0.65)
        thru = Text("Line through the origin, slope k", font_size=24).shift(RIGHT * 2.35 + UP * 0.9)
        self.play(FadeIn(thru), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.65 - 0.65)

        self.play(FadeOut(thru), run_time=0.5)
        ax2 = Axes(
            x_range=[-4, 4, 1],
            y_range=[-3, 3, 1],
            x_length=4.8,
            y_length=3.2,
            axis_config={"include_numbers": True, "font_size": 18},
        ).shift(RIGHT * 2.1 + DOWN * 0.1)
        h1 = ax2.plot(lambda x: 2.0 / x, x_range=[0.35, 4], color=ORANGE)
        h2 = ax2.plot(lambda x: 2.0 / x, x_range=[-4, -0.35], color=ORANGE)
        ilab = MathTex(r"y=\frac{k}{x}", font_size=34).next_to(ax2, UP, buff=0.08)
        self.play(FadeIn(ax2), run_time=0.65)
        self.play(Create(h1), Create(h2), run_time=0.65)
        self.play(Write(ilab), run_time=0.65)
        self.wait(d[3] - 0.65 * 3 - 0.5)

        self.play(FadeOut(dlab), run_time=0.5)
        asym = Text("Vertical asymptote x = 0", font_size=24, color=YELLOW).shift(LEFT * 2.0 + DOWN * 1.55)
        self.play(FadeIn(asym), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.5)

        self.play(FadeOut(asym), run_time=0.5)
        ax_line = DashedLine(ax2.c2p(0, -3), ax2.c2p(0, 3), color=GRAY)
        self.play(Create(ax_line), run_time=0.65)
        note = Text("Branches approach axes, never touch", font_size=24).shift(RIGHT * 2.0 + DOWN * 1.45)
        self.play(FadeIn(note), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(note), FadeOut(ax_line), run_time=0.5)
        ktxt = Text("Larger |k| stretches branches", font_size=26).shift(DOWN * 1.35)
        self.play(Write(ktxt), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(ktxt), run_time=0.5)
        cmp = VGroup(
            Text("Direct: proportional line", font_size=26, color=BLUE),
            Text("Inverse: reciprocal curve", font_size=26, color=ORANGE),
        ).arrange(DOWN, buff=0.35).shift(DOWN * 1.05)
        self.play(FadeIn(cmp), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(cmp), run_time=0.5)
        apps = Text("Cost per item ↔ direct; shared work ↔ inverse", font_size=24).shift(DOWN * 1.05)
        self.play(Write(apps), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(apps), run_time=0.5)
        pick = Text("From words: choose y = kx or y = k/x", font_size=28).shift(DOWN * 1.0)
        self.play(FadeIn(pick), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(FadeOut(pick), FadeOut(ax1), FadeOut(line), FadeOut(ax2), FadeOut(h1), FadeOut(h2), FadeOut(ilab), FadeOut(t), run_time=0.5)
        self.wait(0.5)
