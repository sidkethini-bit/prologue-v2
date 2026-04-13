from manim import *


class BarGraph232Scene(Scene):
    D = [6.28, 5.38, 5.08, 5.0, 4.85, 5.53, 6.28, 5.08, 7.03, 6.42]

    def construct(self):
        d = self.D
        base_y = -2.0

        def make_bar(x, h, col):
            hh = max(0.2, h)
            r = Rectangle(
                width=0.65,
                height=hh,
                color=col,
                fill_opacity=0.92,
                stroke_width=3,
            )
            r.move_to(np.array([x, base_y + hh / 2, 0]))
            return r

        title = Text("Bar Graph Fun!", font_size=46, color=BLUE_B)
        self.play(Write(title), run_time=2.0)
        self.wait(d[0] - 2.0)

        self.play(FadeOut(title), run_time=0.5)
        data_txt = Text("Data = answers we collect", font_size=34, color=YELLOW)
        self.play(FadeIn(data_txt), run_time=0.85)
        self.wait(d[1] - 0.85 - 0.5)

        self.play(FadeOut(data_txt), run_time=0.5)
        q = Text("Favorite color?", font_size=36, color=WHITE)
        rdot = Dot(color=RED, radius=0.18).next_to(q, DOWN, buff=0.5).shift(LEFT * 2.2)
        bdot = Dot(color=BLUE, radius=0.18).next_to(q, DOWN, buff=0.5)
        gdot = Dot(color=GREEN, radius=0.18).next_to(q, DOWN, buff=0.5).shift(RIGHT * 2.2)
        labs = VGroup(
            Text("Red", font_size=26, color=RED).next_to(rdot, DOWN, buff=0.15),
            Text("Blue", font_size=26, color=BLUE).next_to(bdot, DOWN, buff=0.15),
            Text("Green", font_size=26, color=GREEN).next_to(gdot, DOWN, buff=0.15),
        )
        self.play(FadeIn(q), run_time=0.55)
        self.play(FadeIn(VGroup(rdot, bdot, gdot)), run_time=0.65)
        self.play(FadeIn(labs), run_time=0.65)
        self.wait(d[2] - 0.55 - 0.65 - 0.65 - 0.5)

        self.play(FadeOut(q), FadeOut(labs), FadeOut(VGroup(rdot, bdot, gdot)), run_time=0.5)
        axis = Line(LEFT * 3.5 + DOWN * 2, RIGHT * 3.5 + DOWN * 2, color=GRAY_A)
        self.play(Create(axis), run_time=0.65)
        xl = VGroup(
            Text("Red", font_size=28, color=RED).move_to(np.array([-2.0, base_y - 0.55, 0])),
            Text("Blue", font_size=28, color=BLUE).move_to(np.array([0.0, base_y - 0.55, 0])),
            Text("Green", font_size=28, color=GREEN).move_to(np.array([2.0, base_y - 0.55, 0])),
        )
        self.play(FadeIn(xl), run_time=0.65)
        n2 = Text("2", font_size=40, color=RED).move_to(np.array([-2.0, base_y + 0.35, 0]))
        self.play(FadeIn(n2), run_time=0.65)
        self.wait(d[3] - 0.5 - 0.65 - 0.65 - 0.65)

        n3 = Text("3", font_size=40, color=BLUE).move_to(np.array([0.0, base_y + 0.35, 0]))
        self.play(FadeIn(n3), run_time=0.65)
        self.wait(d[4] - 0.65)

        n4 = Text("4", font_size=40, color=GREEN).move_to(np.array([2.0, base_y + 0.35, 0]))
        self.play(FadeIn(n4), run_time=0.65)
        self.wait(d[5] - 0.65)

        self.play(FadeOut(n2), FadeOut(n3), FadeOut(n4), run_time=0.5)
        b_r = make_bar(-2.0, 0.9, RED)
        b_b = make_bar(0.0, 1.35, BLUE)
        b_g = make_bar(2.0, 1.8, GREEN)
        self.play(GrowFromCenter(b_r), run_time=0.85)
        self.play(GrowFromCenter(b_b), run_time=0.85)
        self.play(GrowFromCenter(b_g), run_time=0.85)
        self.wait(d[6] - 0.5 - 0.85 * 3)

        hi = SurroundingRectangle(b_g, color=YELLOW, buff=0.12)
        self.play(Create(hi), run_time=0.65)
        self.wait(d[7] - 0.65)

        self.play(FadeOut(hi), run_time=0.5)
        cap = Text("Bar graph: same width, different heights", font_size=30, color=TEAL)
        cap.to_edge(UP)
        self.play(FadeIn(cap), run_time=0.85)
        self.wait(d[8] - 0.85 - 0.5)

        self.play(FadeOut(cap), run_time=0.5)
        out = Text("Collect data & graph it!", font_size=36, color=PURPLE_A)
        self.play(Write(out), run_time=1.0)
        self.wait(d[9] - 1.0 - 0.5)

        self.play(
            FadeOut(out),
            FadeOut(b_r),
            FadeOut(b_b),
            FadeOut(b_g),
            FadeOut(xl),
            FadeOut(axis),
            run_time=0.5,
        )
        self.wait(0.5)
