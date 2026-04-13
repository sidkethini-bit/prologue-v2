from manim import *


class WorkIntegralCalculusScene(Scene):
    D = [7.54, 8.35, 8.19, 9.36, 8.23, 9.03, 7.51, 8.35, 8.40, 6.26]

    def construct(self):
        d = self.D
        title = Text("Work as an integral", font_size=40, color=GOLD)
        self.play(Write(title), run_time=0.6)
        self.wait(d[0] - 0.6)

        self.play(title.animate.scale(0.45).to_edge(UP), run_time=0.5)
        t1 = Text("Work: force through distance along motion", font_size=28).to_edge(DOWN)
        self.play(FadeIn(t1), run_time=0.6)
        self.wait(d[1] - 0.5 - 0.6)

        self.play(FadeOut(t1), run_time=0.5)
        ax = Axes(
            x_range=[0, 4.5, 1],
            y_range=[0, 3.5, 1],
            x_length=5.0,
            y_length=2.8,
            axis_config={"include_tip": True},
        ).shift(LEFT * 0.2 + UP * 0.15)
        lbl = MathTex(r"W \approx \sum F\,\Delta x", font_size=34).next_to(ax, UP, buff=0.15)
        self.play(Create(ax), Write(lbl), run_time=0.8)
        self.wait(d[2] - 0.5 - 0.8)

        self.play(FadeOut(lbl), run_time=0.5)
        f_graph = ax.plot(lambda x: 0.35 * x + 0.4, x_range=[0.2, 4.2], color=BLUE)
        self.play(Create(f_graph), run_time=0.7)
        dx_rect = Rectangle(width=0.45, height=1.15, color=YELLOW, fill_opacity=0.35).move_to(
            ax.c2p(2.0, 0.55) + UP * 0.55
        )
        self.play(FadeIn(dx_rect), run_time=0.6)
        self.wait(d[3] - 0.5 - 0.7 - 0.6)

        self.play(FadeOut(dx_rect), run_time=0.5)
        eq = MathTex(r"dW \approx F(x)\,dx", font_size=36).next_to(ax, DOWN, buff=0.25)
        self.play(Write(eq), run_time=0.7)
        self.wait(d[4] - 0.5 - 0.7)

        self.play(FadeOut(eq), run_time=0.5)
        spring = MathTex(r"F = kx \text{ (spring)}", font_size=32, color=TEAL).next_to(ax, DOWN, buff=0.2)
        line_spring = ax.plot(lambda x: 0.55 * x, x_range=[0.15, 3.8], color=TEAL)
        self.play(FadeOut(f_graph), Create(line_spring), Write(spring), run_time=0.9)
        self.wait(d[5] - 0.5 - 0.9)

        self.play(FadeOut(spring), run_time=0.5)
        area_note = Text("Area under F vs x = work to stretch", font_size=26, color=GREEN).to_edge(DOWN)
        region = ax.get_area(line_spring, x_range=[0.15, 3.2], color=GREEN, opacity=0.35)
        self.play(FadeIn(area_note), FadeIn(region), run_time=0.8)
        self.wait(d[6] - 0.5 - 0.8)

        self.play(FadeOut(area_note), FadeOut(region), run_time=0.5)
        pump = Text("Pumping: each layer × lift height adds up", font_size=26).to_edge(DOWN)
        self.play(FadeIn(pump), run_time=0.65)
        self.wait(d[7] - 0.5 - 0.65)

        self.play(FadeOut(pump), run_time=0.5)
        both = Text("Same Riemann picture: small (force)×(distance) pieces", font_size=24).to_edge(DOWN)
        self.play(FadeIn(both), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(both), run_time=0.5)
        fin = MathTex(r"W = \int F(x)\,dx", font_size=38, color=GOLD).next_to(ax, DOWN, buff=0.3)
        self.play(Write(fin), run_time=0.8)
        self.wait(d[9] - 0.5 - 0.8)

        self.play(FadeOut(title), FadeOut(ax), FadeOut(line_spring), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
