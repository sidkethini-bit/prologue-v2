from manim import *


class HalfLifeDecayScene(Scene):
    D = [7.58, 6.94, 6.2, 6.57, 8.41, 7.4, 6.57, 7.49, 7.3, 6.02]

    def construct(self):
        d = self.D

        t0 = Text("Exponential decay: shrink by a fixed factor", font_size=30, color=BLUE)
        self.play(Write(t0), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(FadeOut(t0), run_time=0.5)
        hl = Text("Half-life: time for half to decay", font_size=32, color=TEAL)
        self.play(Write(hl), run_time=0.7)
        self.wait(d[1] - 0.7 - 0.5)

        self.play(FadeOut(hl), run_time=0.5)
        p100 = Text("100%", font_size=48, color=GREEN).move_to(UP * 0.5)
        bar = Rectangle(width=4, height=0.7, color=GREEN, fill_opacity=0.5).move_to(DOWN * 0.2)
        self.play(Write(p100), GrowFromCenter(bar), run_time=0.75)
        self.wait(d[2] - 0.75 - 0.5)

        self.play(FadeOut(p100), run_time=0.5)
        p50 = Text("50%", font_size=44, color=YELLOW).move_to(UP * 0.5)
        bar2 = Rectangle(width=2, height=0.7, color=YELLOW, fill_opacity=0.5).move_to(DOWN * 0.2)
        self.play(ReplacementTransform(bar, bar2), Write(p50), run_time=0.8)
        self.wait(d[3] - 0.8 - 0.5)

        self.play(FadeOut(p50), run_time=0.5)
        p25 = Text("25%", font_size=44, color=ORANGE).move_to(UP * 0.5)
        bar3 = Rectangle(width=1, height=0.7, color=ORANGE, fill_opacity=0.5).move_to(DOWN * 0.2)
        self.play(ReplacementTransform(bar2, bar3), Write(p25), run_time=0.85)
        self.wait(d[4] - 0.85 - 0.5)

        self.play(FadeOut(p25), run_time=0.5)
        mult = Text("× ½ each step  (not minus a flat amount)", font_size=28).to_edge(DOWN)
        self.play(Write(mult), run_time=0.7)
        self.wait(d[5] - 0.7 - 0.5)

        self.play(FadeOut(mult), run_time=0.5)
        axes = Axes(x_range=[0, 4, 1], y_range=[0, 1.2, 0.5], x_length=5.5, y_length=3,
                    axis_config={"include_tip": True, "font_size": 22}).shift(DOWN * 0.4)
        decay = axes.plot(lambda x: 0.5**x, x_range=[0, 4], color=RED)
        self.play(Create(axes), Create(decay), run_time=0.85)
        self.wait(d[6] - 0.85 - 0.5)

        self.play(FadeOut(axes), FadeOut(decay), FadeOut(bar3), run_time=0.55)
        lin = Text("Linear drop ≠ halving pattern", font_size=28)
        self.play(Write(lin), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.55)

        self.play(FadeOut(lin), run_time=0.5)
        use = Text("Carbon dating, medicine, safety", font_size=28, color=GREEN)
        self.play(Write(use), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(use), run_time=0.5)
        recap = Text("Half-life = repeated × one half", font_size=32, color=GOLD)
        self.play(Write(recap), run_time=0.6)
        self.wait(d[9] - 0.6 - 0.5 - 0.55 - 0.5)

        self.play(FadeOut(recap), run_time=0.55)
        self.wait(0.5)
