from manim import *


class AccumulationFunctionScene(Scene):
    D = [8.52, 8.04, 7.63, 8.19, 9.22, 8.81, 8.79, 8.11, 6.53, 7.10]

    def construct(self):
        d = self.D
        title = Text("Accumulation F(x)", font_size=42, color=GOLD)
        self.play(Write(title), run_time=0.6)
        self.wait(d[0] - 0.6)

        self.play(title.animate.scale(0.45).to_edge(UP), run_time=0.5)
        ax = Axes(
            x_range=[-0.2, 4.2, 0.5],
            y_range=[-1.2, 1.8, 0.5],
            x_length=7.0,
            y_length=3.5,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.45)
        a_val = 0.5

        def f_fn(t):
            return 0.9 * np.sin(1.4 * t) + 0.15 * t

        graph = ax.plot(f_fn, x_range=[0.15, 3.95], color=BLUE)
        self.play(Create(ax), Create(graph), run_time=0.85)
        x_a = 1.0
        area0 = ax.get_area(graph, x_range=[a_val, x_a], color=YELLOW, opacity=0.45)
        edge0 = DashedLine(ax.c2p(x_a, 0), ax.c2p(x_a, f_fn(x_a)), color=RED)
        a_dot = Dot(ax.c2p(a_val, 0), color=GREEN)
        self.play(FadeIn(a_dot), FadeIn(area0), Create(edge0), run_time=0.7)
        x_b = 1.55
        area_slide = ax.get_area(graph, x_range=[a_val, x_b], color=YELLOW, opacity=0.45)
        edge_b = DashedLine(ax.c2p(x_b, 0), ax.c2p(x_b, f_fn(x_b)), color=RED)
        self.play(ReplacementTransform(area0, area_slide), ReplacementTransform(edge0, edge_b), run_time=0.9)
        self.wait(d[1] - 0.5 - 0.85 - 0.7 - 0.9)

        x_c = 2.2
        area_pos = ax.get_area(graph, x_range=[a_val, x_c], color=YELLOW, opacity=0.45)
        edge_c = DashedLine(ax.c2p(x_c, 0), ax.c2p(x_c, f_fn(x_c)), color=RED)
        self.play(ReplacementTransform(area_slide, area_pos), ReplacementTransform(edge_b, edge_c), run_time=0.95)
        self.wait(d[2] - 0.5 - 0.95)

        x_d = 3.05
        area_mix = ax.get_area(graph, x_range=[a_val, x_d], color=YELLOW, opacity=0.45)
        edge_d = DashedLine(ax.c2p(x_d, 0), ax.c2p(x_d, f_fn(x_d)), color=RED)
        self.play(ReplacementTransform(area_pos, area_mix), ReplacementTransform(edge_c, edge_d), run_time=0.95)
        self.wait(d[3] - 0.5 - 0.95)

        self.play(FadeOut(title), run_time=0.5)
        Fdef = MathTex(r"F(x) = \int_a^x f(t)\,dt", font_size=34).to_edge(UP)
        self.play(Write(Fdef), run_time=0.8)
        self.wait(d[4] - 0.5 - 0.8)

        lim = Text("x only appears in the upper limit; t is the dummy variable", font_size=24).to_edge(DOWN)
        self.play(FadeIn(lim), run_time=0.65)
        self.wait(d[5] - 0.5 - 0.65)

        self.play(FadeOut(lim), run_time=0.5)
        ft = MathTex(r"\text{FTC: } F'(x) = f(x) \text{ (continuous }f\text{)}", font_size=26).to_edge(DOWN)
        self.play(Write(ft), run_time=0.8)
        self.wait(d[6] - 0.5 - 0.8)

        self.play(FadeOut(ft), run_time=0.5)
        self.play(Indicate(area_mix, scale_factor=1.02), run_time=0.7)
        self.wait(d[7] - 0.5 - 0.7)

        self.play(FadeOut(Fdef), run_time=0.5)
        wide = Text("Widening shade = growth of ∫_a^x f(t) dt", font_size=26, color=TEAL).to_edge(UP)
        self.play(FadeIn(wide), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(wide), run_time=0.5)
        recap = Text("The moving upper limit is the heart of the story", font_size=28).to_edge(DOWN)
        self.play(FadeIn(recap), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65 - 0.5 - 0.5)

        self.play(
            FadeOut(ax),
            FadeOut(graph),
            FadeOut(a_dot),
            FadeOut(area_mix),
            FadeOut(edge_d),
            FadeOut(recap),
            run_time=0.5,
        )
        self.wait(0.5)
        self.wait(1.35)
