from manim import *


class FunctionTransformSyncedScene(Scene):
    D = [6.288, 5.544, 6.096, 6.024, 6.48, 6.984, 6.264]

    def construct(self):
        d = self.D

        def axes():
            return Axes(
                x_range=[-3, 5, 1],
                y_range=[-1, 9, 2],
                x_length=6.2,
                y_length=3.8,
                axis_config={"include_numbers": True, "font_size": 22},
            ).move_to(UP * 0.05)

        # seg 0
        title = Text("Function transformations", font_size=40, color=GOLD).to_edge(UP, buff=0.3)
        sub = Text("Shifts and stretches", font_size=30, color=GREY_A).next_to(title, DOWN, buff=0.2)
        self.play(Write(title), FadeIn(sub), run_time=1.6)
        self.play(Write(Text("Same shape — new position and scale", font_size=26, color=WHITE).move_to(DOWN * 0.3)), run_time=1.2)
        self.wait(d[0] - 2.8)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.55)

        # seg 1 — parent x^2
        ax = axes()
        c0 = ax.plot(lambda x: x**2, x_range=[-2.6, 2.6], color=BLUE, stroke_width=3)
        lbl = MathTex(r"y = x^2", font_size=36, color=BLUE).next_to(ax, UP, buff=0.2)
        self.play(Create(ax), run_time=1.6)
        self.play(Create(c0), Write(lbl), run_time=1.4)
        self.wait(d[1] - 3.0)
        self.play(FadeOut(ax), FadeOut(c0), FadeOut(lbl), run_time=0.55)

        # seg 2 — vertical shift f+k
        ax2 = axes()
        c1 = ax2.plot(lambda x: x**2 + 2, x_range=[-2.5, 2.5], color=GREEN, stroke_width=3)
        lb2 = MathTex(r"y = x^2 + 2", font_size=34, color=GREEN).next_to(ax2, UP, buff=0.2)
        arr = Arrow(ax2.c2p(0, 0), ax2.c2p(0, 2), color=YELLOW, buff=0.08, stroke_width=2)
        self.play(Create(ax2), run_time=1.2)
        self.play(Create(c1), Write(lb2), run_time=1.3)
        self.play(Create(arr), run_time=0.7)
        self.wait(d[2] - 3.2)
        self.play(FadeOut(ax2), FadeOut(c1), FadeOut(lb2), FadeOut(arr), run_time=0.55)

        # seg 3 — horizontal shift (x-h)^2
        ax3 = axes()
        c2 = ax3.plot(lambda x: (x - 2) ** 2, x_range=[-0.4, 4.6], color=RED, stroke_width=3)
        lb3 = MathTex(r"y = (x-2)^2", font_size=34, color=RED).next_to(ax3, UP, buff=0.2)
        self.play(Create(ax3), run_time=1.2)
        self.play(Create(c2), Write(lb3), run_time=1.3)
        self.play(Create(Arrow(ax3.c2p(0, 0), ax3.c2p(2, 0), color=YELLOW, buff=0.08)), run_time=0.7)
        self.wait(d[3] - 3.2)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.55)

        # seg 4 — vertical stretch a f(x)
        ax4 = axes()
        c3 = ax4.plot(lambda x: 2 * x**2, x_range=[-2.2, 2.2], color=ORANGE, stroke_width=3)
        lb4 = MathTex(r"y = 2x^2", font_size=36, color=ORANGE).next_to(ax4, UP, buff=0.2)
        self.play(Create(ax4), run_time=1.2)
        self.play(Create(c3), Write(lb4), run_time=1.3)
        self.play(Write(Text("taller points", font_size=24, color=ORANGE).to_edge(DOWN, buff=0.35)), run_time=0.7)
        self.wait(d[4] - 3.2)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.55)

        # seg 5 — horizontal f(bx)
        ax5 = axes()
        c4 = ax5.plot(lambda x: (2 * x) ** 2, x_range=[-1.4, 1.4], color=PURPLE, stroke_width=3)
        lb5 = MathTex(r"y = (2x)^2", font_size=34, color=PURPLE).next_to(ax5, UP, buff=0.2)
        self.play(Create(ax5), run_time=1.2)
        self.play(Create(c4), Write(lb5), run_time=1.4)
        self.play(Write(Text("horizontal squeeze", font_size=24, color=PURPLE).to_edge(DOWN, buff=0.35)), run_time=0.8)
        self.wait(d[5] - 3.4)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # seg 6 — summary
        s1 = Text("1. Parent shape", font_size=28, color=BLUE).move_to(UP * 1.0)
        s2 = Text("2. Shifts (inside / outside x)", font_size=28, color=YELLOW).move_to(ORIGIN)
        s3 = Text("3. Vertical and horizontal scale", font_size=28, color=GREEN).move_to(DOWN * 1.0)
        self.play(Write(s1), run_time=1.0)
        self.play(Write(s2), run_time=1.0)
        self.play(Write(s3), run_time=1.0)
        self.wait(d[6] - 3.0)
