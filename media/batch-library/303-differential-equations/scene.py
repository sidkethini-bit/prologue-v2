from manim import *
import numpy as np

class LogisticGrowthScene(Scene):
    D = [10.97, 8.62, 8.52, 8.62, 8.71, 8.45, 7.78, 8.74, 9.31, 6.94]
    def construct(self):
        d = self.D
        title = Text("Logistic growth", font_size=40, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        self.wait(d[0] - 0.55)

        eq = MathTex(r"\frac{dP}{dt} = rP\Big(1-\frac{P}{K}\Big)", font_size=32).next_to(title, DOWN, buff=0.2)
        self.play(Write(eq), run_time=0.55)
        self.wait(d[1] - 0.55)

        ax = Axes(
            x_range=[0, 4.5, 1],
            y_range=[0, 1.35, 0.25],
            x_length=8.0,
            y_length=4.0,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.4)
        xl = ax.get_x_axis_label("t")
        yl = ax.get_y_axis_label("P")

        def logistic(t, r=1.2, K=1.0, P0=0.08):
            return K / (1 + ((K - P0) / P0) * np.exp(-r * t))

        curve = ax.plot(lambda t: logistic(t), x_range=[0.01, 4.45], color=BLUE, stroke_width=3.2)
        cap_line = DashedLine(ax.c2p(0, 1), ax.c2p(4.4, 1), color=YELLOW)

        self.play(Create(ax), Write(xl), Write(yl), run_time=0.65)
        self.play(Create(curve), run_time=0.85)
        self.wait(d[2] - 0.65 - 0.85)

        self.play(Create(cap_line), run_time=0.55)
        klab = MathTex(r"K", font_size=32, color=YELLOW).next_to(cap_line, RIGHT, buff=0.1)
        self.play(FadeIn(klab), run_time=0.5)
        self.wait(d[3] - 0.55 - 0.5)

        self.play(FadeOut(klab), run_time=0.5)
        early = Text("Early: nearly exponential while P ≪ K", font_size=24).to_edge(DOWN)
        self.play(FadeIn(early), run_time=0.55)
        self.wait(d[4] - 0.55)

        self.play(FadeOut(early), run_time=0.5)
        bend = Text("Middle: curvature bends as competition kicks in", font_size=24).to_edge(DOWN)
        self.play(FadeIn(bend), run_time=0.55)
        self.wait(d[5] - 0.55)

        self.play(FadeOut(bend), run_time=0.5)
        late = Text("Late: saturates toward carrying capacity K", font_size=24).to_edge(DOWN)
        self.play(FadeIn(late), run_time=0.55)
        self.wait(d[6] - 0.55)

        self.play(FadeOut(late), run_time=0.5)
        self.play(Indicate(curve, scale_factor=1.02), run_time=0.55)
        self.wait(d[7] - 0.55)

        self.play(FadeOut(eq), run_time=0.5)
        stab = Text("K is stable; zero population is unstable for r>0", font_size=22).shift(UP * 2.05)
        self.play(FadeIn(stab), run_time=0.55)
        self.wait(d[8] - 0.55)

        self.play(FadeOut(stab), FadeOut(title), FadeOut(ax), FadeOut(xl), FadeOut(yl), FadeOut(curve), FadeOut(cap_line), run_time=0.55)
        fin = Text("S-curve: resource limits cap exponential instinct", font_size=28).shift(UP * 0.1)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.55 - 0.6)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
