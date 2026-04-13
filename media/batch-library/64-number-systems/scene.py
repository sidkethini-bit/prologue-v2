from manim import *


class FactorGridGcdLcmScene(Scene):
    D = [6.7, 5.27, 6.36, 6.02, 6.02, 6.36, 6.5, 6.5, 5.68, 4.97]

    def construct(self):
        d = self.D
        title = Text("GCD and LCM from factor overlap", font_size=36, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=0.9)
        self.wait(d[0] - 0.9)

        a12 = MathTex(r"12 = 2^2 \cdot 3", font_size=38).shift(UP * 1.2 + LEFT * 2.8)
        a18 = MathTex(r"18 = 2 \cdot 3^2", font_size=38).shift(UP * 1.2 + RIGHT * 2.8)
        self.play(FadeIn(a12), FadeIn(a18), run_time=0.85)
        self.wait(d[1] - 0.85)

        lab2 = Text("prime 2", font_size=24).shift(LEFT * 2.5 + DOWN * 0.2)
        lab3 = Text("prime 3", font_size=24).shift(RIGHT * 0.2 + DOWN * 0.2)
        self.play(FadeIn(lab2), FadeIn(lab3), run_time=0.65)
        s = 0.42
        y12 = []
        for k in range(2):
            sq = Square(side_length=s, color=YELLOW, fill_opacity=0.55, stroke_width=2).shift(
                LEFT * 2.5 + UP * (0.5 - k * s * 1.1)
            )
            y12.append(sq)
        y12.append(
            Square(side_length=s, color=YELLOW, fill_opacity=0.55, stroke_width=2).shift(
                RIGHT * 0.2 + UP * 0.5
            )
        )
        g12 = VGroup(*y12)
        cap = Text("12", font_size=30, color=YELLOW).next_to(g12, LEFT, buff=0.35)
        self.play(FadeIn(cap), *[GrowFromCenter(x) for x in y12], run_time=1.0)
        self.wait(d[2] - 1.0 - 0.65)

        g18 = VGroup()
        g18.add(
            Square(side_length=s, color=GREEN, fill_opacity=0.45, stroke_width=2).shift(
                LEFT * 2.5 + UP * 0.5
            )
        )
        for k in range(2):
            g18.add(
                Square(side_length=s, color=GREEN, fill_opacity=0.45, stroke_width=2).shift(
                    RIGHT * 0.2 + UP * (0.5 - k * s * 1.1)
                )
            )
        cap2 = Text("18", font_size=30, color=GREEN).next_to(
            VGroup(g18[1], g18[2]), RIGHT, buff=0.35
        )
        self.play(FadeIn(cap2), *[GrowFromCenter(x) for x in g18], run_time=1.0)
        self.wait(d[3] - 1.0)

        ov1 = SurroundingRectangle(y12[0], color=ORANGE, buff=0.02)
        ov2 = SurroundingRectangle(y12[2], color=ORANGE, buff=0.02)
        self.play(Create(ov1), Create(ov2), run_time=0.75)
        self.wait(d[4] - 0.75)

        self.play(FadeOut(ov1), FadeOut(ov2), run_time=0.5)
        gcdt = MathTex(r"\mathrm{GCD} = 2 \cdot 3 = 6", font_size=40, color=ORANGE).to_edge(DOWN)
        self.play(Write(gcdt), run_time=1.0)
        self.wait(d[5] - 1.0 - 0.5)

        self.play(FadeOut(gcdt), run_time=0.5)
        lcm_hint = Text("Take the larger power of each prime", font_size=28).to_edge(DOWN)
        self.play(FadeIn(lcm_hint), run_time=0.75)
        br = Brace(VGroup(*y12[:2], g18[2]), LEFT, color=GRAY)
        self.play(Create(br), run_time=0.65)
        self.wait(d[6] - 0.75 - 0.65 - 0.5)

        self.play(FadeOut(br), FadeOut(lcm_hint), run_time=0.5)
        lcmt = MathTex(r"\mathrm{LCM} = 2^2 \cdot 3^2 = 36", font_size=38, color=PURPLE).to_edge(DOWN)
        self.play(Write(lcmt), run_time=1.05)
        self.wait(d[7] - 1.05 - 0.5)

        self.play(FadeOut(lcmt), run_time=0.5)
        rec = Text("Overlap → GCD    Cover both → LCM", font_size=30).to_edge(DOWN)
        self.play(FadeIn(rec), run_time=0.85)
        self.wait(d[8] - 0.85 - 0.5)

        self.play(FadeOut(rec), run_time=0.5)
        fin = Text("Prime factors tell the whole story", font_size=34, color=BLUE).to_edge(DOWN)
        self.play(Write(fin), run_time=0.85)
        self.wait(d[9] - 0.85 - 0.5)

        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
