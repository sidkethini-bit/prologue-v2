from manim import *
import numpy as np


class InverseReflectionSyncedScene(Scene):
    D = [5.616, 6.384, 4.584, 6.48, 6.36, 5.472, 6.456]

    def construct(self):
        d = self.D

        # seg 0
        title = Text("Inverse functions", font_size=42, color=GOLD).to_edge(UP, buff=0.35)
        sub = Text("Swap inputs and outputs — each undoes the other", font_size=26, color=WHITE)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(sub, shift=UP * 0.15), run_time=1.4)
        self.wait(d[0] - 2.6)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.55)

        # seg 1
        refl = Text("Reflect the graph across", font_size=30, color=BLUE).move_to(UP * 0.5)
        diag = MathTex(r"y = x", font_size=40, color=YELLOW).move_to(DOWN * 0.2)
        self.play(Write(refl), run_time=1.4)
        self.play(Write(diag), run_time=1.4)
        self.wait(d[1] - 2.8)
        self.play(FadeOut(refl), FadeOut(diag), run_time=0.55)

        # seg 2
        oto = Text("Need one-to-one so the inverse is a function", font_size=28, color=WHITE)
        oto.move_to(ORIGIN)
        self.play(Write(oto), run_time=2.2)
        self.wait(d[2] - 2.2)
        self.play(FadeOut(oto), run_time=0.55)

        # seg 3
        ax = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 6, 1],
            x_length=5.5,
            y_length=4,
            axis_config={"include_numbers": True, "font_size": 22},
        ).move_to(LEFT * 0.2 + DOWN * 0.1)
        par = ax.plot(lambda x: x**2, x_range=[0, 2.35], color=BLUE, stroke_width=3)
        dom = MathTex(r"y = x^2,\; x \geq 0", font_size=32, color=BLUE).next_to(ax, UP, buff=0.15)
        self.play(Create(ax), run_time=1.4)
        self.play(Create(par), Write(dom), run_time=1.8)
        self.wait(d[3] - 3.2)
        self.play(FadeOut(dom), run_time=0.55)

        # seg 4
        yx = ax.plot(lambda x: x, x_range=[0, 4.8], color=YELLOW, stroke_width=2)
        yx_d = DashedVMobject(yx, num_dashes=28)
        yx_lbl = MathTex(r"y = x", font_size=28, color=YELLOW).move_to(ax.c2p(3.6, 4.2))
        tip = Text("mirror line", font_size=24, color=GREY_A).to_edge(DOWN, buff=0.35)
        self.play(Create(yx_d), Write(yx_lbl), run_time=2.0)
        self.play(Write(tip), run_time=1.3)
        self.wait(d[4] - 3.3)
        self.play(FadeOut(tip), run_time=0.55)

        # seg 5
        invg = ax.plot(lambda x: np.sqrt(x), x_range=[0.05, 5], color=RED, stroke_width=3)
        inv_l = MathTex(r"y = \sqrt{x}", font_size=30, color=RED).next_to(ax.c2p(4.2, np.sqrt(4.2)), UP, buff=0.2)
        tip2 = Text("reflection of the blue curve", font_size=24, color=RED).to_edge(DOWN, buff=0.35)
        self.play(Create(invg), Write(inv_l), run_time=2.2)
        self.play(Write(tip2), run_time=0.4)
        self.wait(d[5] - 2.6)
        self.play(
            FadeOut(ax),
            FadeOut(par),
            FadeOut(yx_d),
            FadeOut(yx_lbl),
            FadeOut(invg),
            FadeOut(inv_l),
            FadeOut(tip2),
            run_time=0.6,
        )

        # seg 6
        sum1 = MathTex(r"\text{inverse} \leftrightarrow \text{reflect across } y=x", font_size=32, color=GOLD)
        sum1.move_to(UP * 0.3)
        sum2 = Text("Restrict the domain when you need one-to-one.", font_size=26, color=WHITE)
        sum2.next_to(sum1, DOWN, buff=0.55)
        self.play(Write(sum1), run_time=1.6)
        self.play(Write(sum2), run_time=1.2)
        self.wait(d[6] - 2.8)
