from manim import *


class StandardToSlopeInterceptScene(Scene):
    D = [7.034, 6.026, 6.746, 6.266, 6.722, 6.002, 6.314, 6.242, 6.242, 6.482]

    def construct(self):
        d = self.D

        std = MathTex(r"2x + 3y = 6", font_size=44, color=BLUE).to_edge(UP)
        self.play(Write(std), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(std.animate.scale(0.85).shift(UP * 0.15), run_time=0.55)
        step1 = MathTex(r"3y = 6 - 2x", font_size=38, color=WHITE).next_to(std, DOWN, buff=0.45)
        self.play(Write(step1), run_time=0.75)
        self.wait(d[1] - 0.55 - 0.75)

        step2 = MathTex(r"y = 2 - \frac{2}{3}x", font_size=38, color=YELLOW).next_to(step1, DOWN, buff=0.35)
        self.play(Write(step2), run_time=0.85)
        self.wait(d[2] - 0.85)

        step3 = MathTex(r"y = -\frac{2}{3}x + 2", font_size=38, color=GREEN).next_to(step2, DOWN, buff=0.35)
        self.play(FadeIn(step3), run_time=0.85)
        self.wait(d[3] - 0.85)

        mnote = Text("slope m = −2/3", font_size=26, color=GREEN).to_edge(DOWN).shift(UP * 0.35)
        self.play(FadeIn(mnote), run_time=0.55)
        self.wait(d[4] - 0.55)

        self.play(FadeOut(mnote), run_time=0.45)
        bnote = Text("y-intercept b = 2", font_size=26, color=ORANGE).to_edge(DOWN).shift(UP * 0.35)
        self.play(FadeIn(bnote), run_time=0.55)
        self.wait(d[5] - 0.45 - 0.55)

        self.play(FadeOut(bnote), FadeOut(std), FadeOut(step1), FadeOut(step2), run_time=0.55)
        self.play(step3.animate.to_edge(UP), run_time=0.55)
        axes = Axes(
            x_range=[-0.5, 4.5, 1],
            y_range=[-0.5, 3.5, 1],
            x_length=6,
            y_length=4.5,
            axis_config={"include_tip": True, "font_size": 22},
        ).shift(DOWN * 0.45)
        self.play(Create(axes), run_time=0.85)
        graph = axes.plot(lambda x: 2 - (2 / 3) * x, x_range=[0, 3], color=YELLOW)
        self.play(Create(graph), run_time=0.75)
        self.wait(d[6] - 0.55 - 0.55 - 0.85 - 0.75)

        same = Text("Same line, two equation forms", font_size=26, color=TEAL).to_edge(DOWN)
        self.play(Write(same), run_time=0.6)
        self.wait(d[7] - 0.6)

        self.play(FadeOut(same), run_time=0.45)
        pref = Text("Standard: neat A, B, C for constraints", font_size=24).to_edge(DOWN)
        self.play(FadeIn(pref), run_time=0.6)
        self.wait(d[8] - 0.45 - 0.6)

        self.play(FadeOut(pref), run_time=0.45)
        care = Text("Watch signs when dividing by B", font_size=26, color=GOLD).to_edge(DOWN)
        self.play(Write(care), run_time=0.6)
        self.wait(d[9] - 0.45 - 0.6 - 0.55 - 0.5)

        self.play(
            FadeOut(care),
            FadeOut(step3),
            FadeOut(graph),
            FadeOut(axes),
            run_time=0.55,
        )
        self.wait(0.5)
