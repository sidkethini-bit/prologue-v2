from manim import *


class ArgandAdditionScene(Scene):
    D = [8.9, 7.03, 7.1, 6.2, 7.78, 8.53, 8.15, 8.3, 7.25, 5.95]

    def construct(self):
        d = self.D
        title = Text("The Argand plane", font_size=40, color=BLUE)
        title.to_edge(UP)
        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 6, 1],
            x_length=5.5,
            y_length=5.5,
            axis_config={"include_tip": True, "numbers_to_include": [1, 2, 3, 4]},
        ).shift(DOWN * 0.35)
        real_lbl = Text("Real", font_size=28).next_to(axes.x_axis, RIGHT)
        imag_lbl = Text("Imaginary", font_size=28).next_to(axes.y_axis, UP)

        self.play(Write(title), run_time=0.85)
        self.play(Create(axes), FadeIn(real_lbl), FadeIn(imag_lbl), run_time=1.35)
        self.wait(d[0] - 2.2)

        ztex = MathTex(r"z = a + bi", font_size=44).next_to(title, DOWN)
        pair = Text("(a , b)", font_size=32).next_to(ztex, DOWN)
        self.play(Write(ztex), run_time=1.0)
        self.play(FadeIn(pair), run_time=0.65)
        self.wait(d[1] - 1.65)

        self.play(FadeOut(ztex), FadeOut(pair), run_time=0.55)
        p1 = Dot(axes.c2p(3, 2), color=YELLOW, radius=0.12)
        l1 = MathTex(r"3+2i", font_size=36, color=YELLOW).next_to(p1, UR, buff=0.15)
        self.play(GrowFromCenter(p1), FadeIn(l1), run_time=0.85)
        self.wait(d[2] - 0.85 - 0.55)

        p2 = Dot(axes.c2p(1, 3), color=GREEN, radius=0.12)
        l2 = MathTex(r"1+3i", font_size=36, color=GREEN).next_to(p2, UL, buff=0.15)
        self.play(GrowFromCenter(p2), FadeIn(l2), run_time=0.85)
        self.wait(d[3] - 0.85)

        a1 = Arrow(
            axes.c2p(0, 0),
            axes.c2p(3, 2),
            buff=0,
            color=YELLOW,
            stroke_width=5,
        )
        a2 = Arrow(
            axes.c2p(0, 0),
            axes.c2p(1, 3),
            buff=0,
            color=GREEN,
            stroke_width=5,
        )
        self.play(Create(a1), run_time=0.75)
        self.play(Create(a2), run_time=0.75)
        self.wait(d[4] - 1.5)

        a2_tail = Arrow(
            axes.c2p(3, 2),
            axes.c2p(4, 5),
            buff=0,
            color=GREEN,
            stroke_width=5,
        )
        self.play(FadeOut(a2), run_time=0.55)
        self.play(Create(a2_tail), run_time=0.85)
        tip_txt = Text("tip to tail", font_size=28, color=GRAY).to_edge(DOWN)
        self.play(FadeIn(tip_txt), run_time=0.55)
        self.wait(d[5] - 0.55 - 0.55 - 0.85)

        sum_arrow = Arrow(
            axes.c2p(0, 0),
            axes.c2p(4, 5),
            buff=0,
            color=RED,
            stroke_width=6,
        )
        psum = Dot(axes.c2p(4, 5), color=RED, radius=0.12)
        lsum = MathTex(r"4+5i", font_size=36, color=RED).next_to(psum, UR, buff=0.12)
        self.play(Create(sum_arrow), GrowFromCenter(psum), FadeIn(lsum), run_time=1.0)
        self.wait(d[6] - 1.0)

        self.play(FadeOut(tip_txt), run_time=0.5)
        eq = MathTex(r"(3+1) + (2+3)i = 4+5i", font_size=32).to_edge(DOWN)
        self.play(Write(eq), run_time=1.15)
        self.wait(d[7] - 1.15 - 0.5)

        self.play(FadeOut(eq), run_time=0.5)
        cap = Text("Coordinates add; vectors add tip to tail", font_size=30, color=BLUE)
        cap.to_edge(DOWN)
        self.play(FadeIn(cap), run_time=0.85)
        self.wait(d[8] - 0.85 - 0.5)

        self.play(FadeOut(cap), run_time=0.5)
        fin = Text("Same sum, clear picture", font_size=36, color=BLUE)
        fin.to_edge(DOWN)
        self.play(Write(fin), run_time=0.85)
        self.wait(d[9] - 0.85 - 0.5)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
