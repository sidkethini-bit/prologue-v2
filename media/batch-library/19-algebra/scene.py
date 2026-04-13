from manim import *


class FactoringBlocksScene(Scene):
    D = [5.496, 4.176, 7.272, 7.392, 6.84, 6.192, 7.2, 6.048]

    def construct(self):
        d = self.D
        S = {"0": 0.65, "1": 0.65, "2": 0.65, "3": 0.65, "4": 0.65, "5": 0.7, "6": 0.65}

        t0 = Text("Factoring = reverse multiplication", font_size=38, color=GOLD).to_edge(UP, buff=0.35)
        t0b = Text("Build with blocks, then un-build.", font_size=26, color=WHITE).next_to(t0, DOWN, buff=0.3)
        self.play(Write(t0), run_time=1.8)
        self.play(FadeIn(t0b, shift=UP * 0.1), run_time=1.5)
        self.wait(d[0] - 3.3)
        self.play(FadeOut(t0), FadeOut(t0b), run_time=S["0"])

        rows, cols = 3, 4
        cell = 0.38
        grid = VGroup()
        for r in range(rows):
            for c in range(cols):
                sq = Square(
                    side_length=cell,
                    fill_color=BLUE,
                    fill_opacity=0.55,
                    stroke_width=2,
                    stroke_color=WHITE,
                ).shift(RIGHT * c * (cell + 0.04) + UP * r * (cell + 0.04))
                grid.add(sq)
        grid.move_to(ORIGIN + UP * 0.3)
        rlab = MathTex(r"3", font_size=34, color=YELLOW).next_to(grid, LEFT, buff=0.25)
        clab = MathTex(r"4", font_size=34, color=YELLOW).next_to(grid, UP, buff=0.2)
        eq = MathTex(r"3 \times 4 = 12", font_size=36, color=GREEN).to_edge(DOWN, buff=0.35)
        self.play(LaggedStart(*[FadeIn(s, scale=0.5) for s in grid], lag_ratio=0.06), run_time=2.2)
        self.play(Write(rlab), Write(clab), Write(eq), run_time=1.2)
        self.wait(d[1] - 3.4)
        self.play(FadeOut(eq), run_time=S["1"])

        rev = Text("Factoring asks: which side lengths\nmake this rectangle?", font_size=28, color=ORANGE).to_edge(DOWN, buff=0.3)
        self.play(Write(rev), run_time=2.0)
        self.wait(d[2] - 2.0)
        self.play(FadeOut(rev), run_time=S["2"])

        pairs = VGroup(
            MathTex(r"12 = 3 \times 4", font_size=30),
            MathTex(r"12 = 2 \times 6", font_size=30),
            MathTex(r"12 = 1 \times 12", font_size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(grid, DOWN, buff=0.55)
        self.play(Write(pairs[0]), run_time=1.2)
        self.play(Write(pairs[1]), run_time=1.2)
        self.play(Write(pairs[2]), run_time=1.2)
        self.wait(d[3] - 3.6)
        self.play(FadeOut(pairs), run_time=S["3"])

        self.play(FadeOut(grid), FadeOut(rlab), FadeOut(clab), run_time=0.6)
        quad = MathTex(r"x^2 + 5x + 6", font_size=40, color=YELLOW).to_edge(UP, buff=0.45)
        hint = Text("Need two numbers: multiply to 6, add to 5", font_size=26, color=WHITE).next_to(quad, DOWN, buff=0.4)
        self.play(Write(quad), run_time=1.5)
        self.play(FadeIn(hint, shift=UP * 0.1), run_time=1.5)
        self.wait(d[4] - 3.0)
        self.play(FadeOut(hint), run_time=S["4"])

        split_eq = MathTex(r"x^2 + 2x + 3x + 6", font_size=36, color=WHITE).move_to(UP * 0.35)
        self.play(ReplacementTransform(quad, split_eq), run_time=2.0)
        grp = Text("Group terms, factor each pair", font_size=26, color=GREEN).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(grp, shift=UP * 0.1), run_time=1.2)
        self.wait(d[5] - 3.2)
        self.play(FadeOut(grp), run_time=S["5"])

        factored = MathTex(r"(x+2)(x+3)", font_size=44, color=GOLD).move_to(ORIGIN)
        area = Text("Same total area — written as a product", font_size=26, color=BLUE).to_edge(DOWN, buff=0.35)
        self.play(FadeOut(split_eq), run_time=0.45)
        self.play(Write(factored), run_time=2.0)
        self.play(FadeIn(area, shift=UP * 0.1), run_time=1.5)
        self.wait(d[6] - 3.5)
        self.play(FadeOut(area), run_time=S["6"])

        end = Text(
            "Factoring unpacks a product\ninto its building blocks.",
            font_size=30,
            color=GOLD,
            line_spacing=1.1,
        ).move_to(ORIGIN + UP * 0.2)
        self.play(Write(end), run_time=2.0)
        self.wait(d[7] - 2.0 - 1.0)
        self.play(FadeOut(end), FadeOut(factored), run_time=1.0)
