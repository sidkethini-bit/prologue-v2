from manim import *


class MultArray236Scene(Scene):
    D = [6.12, 5.23, 6.35, 6.2, 5.98, 5.83, 5.53, 4.7, 5.67, 5.67]

    def construct(self):
        d = self.D

        t0 = Text("Multiplication Arrays", font_size=42, color=BLUE)
        self.play(Write(t0), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(FadeOut(t0), run_time=0.5)
        dots = VGroup(
            *[
                Dot(color=interpolate_color(BLUE, GREEN, (i + j) / 7), radius=0.12)
                for j in range(3)
                for i in range(4)
            ]
        )
        for j in range(3):
            for i in range(4):
                dots[j * 4 + i].move_to(np.array([-1.8 + i * 0.45, 1.0 - j * 0.45, 0]))
        self.play(FadeIn(dots), run_time=1.0)
        self.wait(d[1] - 1.0 - 0.5)

        eq = Text("4 + 4 + 4 = 12  →  3 × 4 = 12", font_size=30, color=YELLOW).next_to(dots, DOWN, buff=0.55)
        self.play(Write(eq), run_time=1.0)
        self.wait(d[2] - 1.0 - 0.5)

        self.play(FadeOut(eq), run_time=0.5)
        prod = Text("rows × dots per row = product", font_size=32, color=TEAL).next_to(dots, DOWN, buff=0.5)
        self.play(FadeIn(prod), run_time=0.85)
        self.wait(d[3] - 0.85 - 0.5)

        self.play(FadeOut(prod), run_time=0.5)
        dots2 = dots.copy()
        self.play(dots2.animate.rotate(PI / 2).shift(LEFT * 0.2), run_time=1.0)
        swap = Text("Still 12 dots — order can swap", font_size=30, color=PINK).to_edge(DOWN)
        self.play(FadeIn(swap), run_time=0.75)
        self.wait(d[4] - 1.0 - 0.75 - 0.5)

        self.play(FadeOut(dots), FadeOut(dots2), FadeOut(swap), run_time=0.5)
        d5 = VGroup(
            *[
                Dot(color=ORANGE, radius=0.12)
                for j in range(2)
                for i in range(5)
            ]
        )
        for j in range(2):
            for i in range(5):
                d5[j * 5 + i].move_to(np.array([-1.6 + i * 0.4, 0.4 - j * 0.4, 0]))
        self.play(FadeIn(d5), run_time=0.85)
        e5 = Text("2 × 5 = 10", font_size=40, color=ORANGE).next_to(d5, DOWN, buff=0.5)
        self.play(Write(e5), run_time=0.85)
        self.wait(d[5] - 0.85 - 0.85 - 0.5)

        self.play(FadeOut(d5), FadeOut(e5), run_time=0.5)
        ra = Text("Arrays = quick repeated adding", font_size=32, color=GREEN)
        self.play(Write(ra), run_time=1.0)
        self.wait(d[6] - 1.0 - 0.5)

        self.play(FadeOut(ra), run_time=0.5)
        rc = Text("Rows ↔ across   Columns ↔ up-down", font_size=30, color=WHITE)
        self.play(FadeIn(rc), run_time=0.85)
        self.wait(d[7] - 0.85 - 0.5)

        self.play(FadeOut(rc), run_time=0.5)
        dr = Text("Draw dots to remember facts!", font_size=34, color=BLUE_B)
        self.play(Write(dr), run_time=1.0)
        self.wait(d[8] - 1.0 - 0.5)

        self.play(FadeOut(dr), run_time=0.5)
        fin = Text("Arrays make × friendly!", font_size=40, color=PURPLE)
        self.play(FadeIn(fin), run_time=0.85)
        self.wait(d[9] - 0.85 - 0.5)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
