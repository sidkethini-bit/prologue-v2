from manim import *


class QuadraticGraphRootsScene(Scene):
    D = [6.866, 7.298, 8.522, 7.298, 7.034, 6.578, 7.298, 7.418, 7.442, 7.754]

    def construct(self):
        d = self.D
        title = Text("Roots from the graph", font_size=40, color=GOLD)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.48).to_edge(UP), run_time=0.55)
        axes = Axes(
            x_range=[-3.5, 3.5, 1],
            y_range=[-5, 5, 1],
            x_length=7,
            y_length=5,
            axis_config={"include_tip": True, "font_size": 22},
        ).shift(DOWN * 0.2)
        self.play(Create(axes), run_time=1.0)
        eq = MathTex(r"y = x^2 - 4", font_size=40, color=YELLOW).next_to(title, DOWN, buff=0.1)
        self.play(Write(eq), run_time=0.85)
        self.wait(d[1] - 0.55 - 1.0 - 0.85)

        graph = axes.plot(lambda x: x**2 - 4, x_range=[-2.9, 2.9], color=BLUE)
        self.play(Create(graph), run_time=1.2)
        xaxis_lbl = Text("Crossing the x-axis means y = 0", font_size=28, color=WHITE).to_edge(DOWN)
        self.play(FadeIn(xaxis_lbl), run_time=0.7)
        self.wait(d[2] - 1.2 - 0.7)

        self.play(FadeOut(xaxis_lbl), run_time=0.5)
        root_lbl = Text("x-intercepts are the real roots", font_size=30, color=GREEN).to_edge(DOWN)
        self.play(FadeIn(root_lbl), run_time=0.75)
        self.wait(d[3] - 0.5 - 0.75)

        self.play(FadeOut(root_lbl), run_time=0.5)
        r1 = Dot(axes.c2p(-2, 0), color=RED, radius=0.12)
        r2 = Dot(axes.c2p(2, 0), color=RED, radius=0.12)
        self.play(FadeIn(r1), FadeIn(r2), run_time=0.65)
        vals = MathTex(r"x=-2,\ x=2", font_size=38, color=RED).next_to(axes, DOWN, buff=0.35)
        self.play(Write(vals), run_time=0.85)
        self.wait(d[4] - 0.5 - 0.65 - 0.85)

        self.play(FadeOut(vals), run_time=0.5)
        fac = MathTex(r"x^2-4=(x-2)(x+2)", font_size=36, color=ORANGE).to_edge(DOWN)
        self.play(Write(fac), run_time=0.95)
        self.wait(d[5] - 0.5 - 0.95)

        self.play(FadeOut(fac), run_time=0.5)
        confirm = MathTex(r"\Rightarrow x=2,\ x=-2", font_size=38, color=GOLD).to_edge(DOWN)
        self.play(Write(confirm), run_time=0.85)
        self.wait(d[6] - 0.5 - 0.85)

        self.play(FadeOut(confirm), run_time=0.5)
        one = Text("One touch → one repeated real root", font_size=28, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(one), run_time=0.7)
        self.wait(d[7] - 0.5 - 0.7)

        self.play(FadeOut(one), run_time=0.5)
        none = Text("No crossing → no real roots on the line", font_size=28, color=PURPLE).to_edge(DOWN)
        self.play(FadeIn(none), run_time=0.75)
        self.wait(d[8] - 0.5 - 0.75)

        self.play(FadeOut(none), run_time=0.5)
        sumup = Text("Ask: where does the parabola meet the x-axis?", font_size=30, color=WHITE).to_edge(DOWN)
        self.play(FadeIn(sumup), run_time=0.8)
        self.wait(d[9] - 0.5 - 0.8)

        self.play(
            FadeOut(sumup),
            FadeOut(r1),
            FadeOut(r2),
            FadeOut(graph),
            FadeOut(eq),
            FadeOut(axes),
            FadeOut(title),
            run_time=0.5,
        )
        self.wait(0.5)
