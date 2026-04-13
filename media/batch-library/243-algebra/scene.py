from manim import *


class ThreePlanesSystemScene(Scene):
    # D[i] = TTS segment i + silence_after (0.65) for A/V alignment
    D = [5.786, 5.09, 5.162, 6.122, 6.026, 5.906, 6.722, 6.29, 6.482, 6.17]

    def construct(self):
        d = self.D

        t0 = Text("Three equations → three planes in space", font_size=32, color=BLUE)
        self.play(Write(t0), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(FadeOut(t0), run_time=0.5)
        floor = Polygon(
            np.array([-2.6, -1.55, 0]),
            np.array([2.4, -1.85, 0]),
            np.array([3.1, 0.15, 0]),
            np.array([-1.8, 0.45, 0]),
            color=BLUE,
            fill_opacity=0.28,
            stroke_width=2,
        )
        self.play(FadeIn(floor), run_time=0.85)
        self.wait(d[1] - 0.5 - 0.85)

        wall_g = Polygon(
            np.array([-2.0, 0.35, 0]),
            np.array([-2.0, 2.65, 0]),
            np.array([0.35, 2.35, 0]),
            np.array([0.55, 0.25, 0]),
            color=GREEN,
            fill_opacity=0.26,
            stroke_width=2,
        )
        self.play(FadeIn(wall_g), run_time=0.8)
        self.wait(d[2] - 0.8)

        wall_r = Polygon(
            np.array([0.45, 0.2, 0]),
            np.array([3.0, 0.05, 0]),
            np.array([2.7, 2.25, 0]),
            np.array([0.4, 2.35, 0]),
            color=RED,
            fill_opacity=0.26,
            stroke_width=2,
        )
        self.play(FadeIn(wall_r), run_time=0.8)
        sol = Dot(np.array([-0.05, 0.15, 0]), color=YELLOW, radius=0.14)
        self.play(FadeIn(sol), run_time=0.55)
        self.wait(d[3] - 0.8 - 0.55)

        self.play(Indicate(sol, color=WHITE, scale_factor=1.2), run_time=0.65)
        self.wait(d[4] - 0.65)

        ln = DashedLine(np.array([-2.3, 0.2, 0]), np.array([2.8, 0.05, 0]), color=GRAY)
        self.play(Create(ln), run_time=0.6)
        hint = Text("Two planes → line of intersection", font_size=24).to_edge(DOWN)
        self.play(FadeIn(hint), run_time=0.55)
        self.wait(d[5] - 0.6 - 0.55)

        self.play(FadeOut(hint), FadeOut(ln), run_time=0.5)
        alg = MathTex(r"x,\,y,\,z", font_size=40, color=GOLD).next_to(sol, UR, buff=0.15)
        self.play(Write(alg), run_time=0.7)
        self.wait(d[6] - 0.5 - 0.7)

        self.play(FadeOut(alg), run_time=0.45)
        row = MathTex(r"\text{elimination}", font_size=32).to_edge(DOWN)
        self.play(Write(row), run_time=0.65)
        self.wait(d[7] - 0.45 - 0.65)

        self.play(FadeOut(row), run_time=0.45)
        uniq = Text("Unique triple satisfies all three", font_size=26, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(uniq), run_time=0.6)
        self.wait(d[8] - 0.45 - 0.6)

        self.play(FadeOut(uniq), run_time=0.45)
        fin = Text("Solution = one point in 3D", font_size=30, color=GOLD)
        self.play(Write(fin), run_time=0.65)
        self.wait(d[9] - 0.45 - 0.65 - 0.55 - 0.5)

        self.play(
            FadeOut(fin),
            FadeOut(floor),
            FadeOut(wall_g),
            FadeOut(wall_r),
            FadeOut(sol),
            run_time=0.55,
        )
        self.wait(0.5)
