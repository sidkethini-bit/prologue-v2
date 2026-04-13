from manim import *


class HorizontalLineTestScene(Scene):
    D = [5.52, 6.2, 7.25, 5.9, 5.9, 6.72, 5.6, 6.57, 6.05, 5.6]

    def construct(self):
        d = self.D
        fs = 30

        h = Text("One-to-one & the horizontal line test", font_size=fs + 4)
        self.play(Write(h), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(FadeOut(h), run_time=0.55)
        ax = Axes(x_range=[-1, 4, 1], y_range=[-1, 5, 1], x_length=5.5, y_length=3.8).shift(DOWN * 0.25)
        lbl = Text("y = f(x)", font_size=26).to_corner(UL)
        self.play(Create(ax), FadeIn(lbl), run_time=0.75)
        self.wait(d[1] - 0.75 - 0.55)

        exp_c = ax.plot(lambda x: 0.15 * np.exp(1.1 * x), x_range=[-0.5, 3.2], color=BLUE)
        hl1 = Line(ax.c2p(-0.5, 2.5), ax.c2p(3.5, 2.5), color=YELLOW, stroke_width=4)
        self.play(Create(exp_c), run_time=0.75)
        self.play(Create(hl1), run_time=0.65)
        pass_txt = Text("≤ 1 hit → passes", font_size=24, color=GREEN).to_edge(DOWN)
        self.play(FadeIn(pass_txt), run_time=0.55)
        self.wait(d[2] - 0.75 - 0.65 - 0.55 - 0.55)

        self.play(FadeOut(exp_c), FadeOut(hl1), FadeOut(pass_txt), run_time=0.55)
        inc = Text("Increasing graphs often pass", font_size=26, color=BLUE)
        self.play(FadeIn(inc), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.55)

        self.play(FadeOut(inc), run_time=0.55)
        para = ax.plot(lambda x: 0.6 * (x - 1.5) ** 2 + 0.3, x_range=[-0.2, 3.2], color=RED)
        hl2 = Line(ax.c2p(-0.5, 2.2), ax.c2p(3.5, 2.2), color=YELLOW, stroke_width=4)
        self.play(Create(para), run_time=0.75)
        self.play(Create(hl2), run_time=0.65)
        fail_txt = Text("≥ 2 hits → fails", font_size=24, color=RED).to_edge(DOWN)
        self.play(FadeIn(fail_txt), run_time=0.55)
        self.wait(d[4] - 0.75 - 0.65 - 0.55 - 0.55)

        self.play(FadeOut(fail_txt), run_time=0.55)
        vtx = Dot(ax.c2p(1.5, 0.3), color=WHITE, radius=0.06)
        cap = Text("Line above vertex can cross twice", font_size=24).next_to(ax, DOWN)
        self.play(FadeIn(vtx), FadeIn(cap), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.55)

        self.play(FadeOut(vtx), FadeOut(cap), run_time=0.55)
        inv = Text("Passing ↔ invertible function (nice inverse)", font_size=26, color=GREEN)
        self.play(FadeIn(inv), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.55)

        self.play(FadeOut(inv), run_time=0.55)
        bad = Text("Failing: same output, many inputs", font_size=26, color=RED)
        self.play(FadeIn(bad), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.55)

        self.play(FadeOut(bad), run_time=0.55)
        slide = Text("Imagine sliding a horizontal ruler: count crossings", font_size=26)
        self.play(Write(slide), run_time=0.75)
        self.wait(d[8] - 0.75 - 0.55)

        self.play(FadeOut(slide), run_time=0.55)
        fin = Text("One-to-one ↔ each output once", font_size=30)
        self.play(Write(fin), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.55)

        self.play(FadeOut(fin), FadeOut(para), FadeOut(hl2), FadeOut(ax), FadeOut(lbl), run_time=0.55)
        self.wait(0.5)
