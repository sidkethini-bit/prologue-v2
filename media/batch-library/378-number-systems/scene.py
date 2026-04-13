from manim import *


class CompositeArrayScene(Scene):
    D = [6.5, 5.3, 5.0, 5.38, 5.0, 6.05, 5.0, 5.3, 4.33, 5.3]

    def construct(self):
        d = self.D

        def make_grid(rows, cols, color=BLUE, scale=0.28):
            rows_v = VGroup()
            for _ in range(rows):
                row = VGroup(*[
                    Square(side_length=scale, stroke_width=2, color=color, fill_opacity=0.35)
                    for _c in range(cols)
                ])
                row.arrange(RIGHT, buff=0)
                rows_v.add(row)
            rows_v.arrange(DOWN, buff=0)
            return rows_v

        intro = Text("Composite numbers: rectangular arrays", font_size=32)
        self.play(Write(intro), run_time=0.5)
        self.wait(d[0] - 0.5)

        self.play(FadeOut(intro), run_time=0.5)
        cap = Text("Same-sized tiles in neat rows and columns", font_size=28)
        self.play(Write(cap), run_time=0.5)
        self.wait(d[1] - 0.5)

        self.play(FadeOut(cap), run_time=0.5)
        g26 = make_grid(2, 6, BLUE)
        g26.move_to(ORIGIN)
        lab26 = MathTex("2 \\times 6 = 12", font_size=36).to_edge(UP)
        self.play(Write(lab26), Create(g26), run_time=0.5)
        self.wait(d[2] - 0.5)

        self.play(FadeOut(g26), run_time=0.5)
        g34 = make_grid(3, 4, GREEN)
        g34.move_to(ORIGIN)
        lab34 = MathTex("3 \\times 4 = 12", font_size=36).to_edge(UP)
        self.play(ReplacementTransform(lab26, lab34), Create(g34), run_time=0.5)
        self.wait(d[3] - 0.5)

        self.play(FadeOut(lab34), run_time=0.5)
        prod = Text("Area of the array equals the product", font_size=28)
        prod.to_edge(UP)
        self.play(Write(prod), run_time=0.5)
        self.wait(d[4] - 0.5)

        self.play(FadeOut(prod), FadeOut(g34), run_time=0.5)
        g17 = make_grid(1, 7, RED, scale=0.32)
        g17.move_to(ORIGIN)
        pr = Text("Seven is prime: only a 1 by 7 strip", font_size=28, color=RED)
        pr.to_edge(UP)
        self.play(Write(pr), Create(g17), run_time=0.5)
        self.wait(d[5] - 0.5)

        self.play(FadeOut(pr), run_time=0.5)
        triv = MathTex("1 \\times 7 = 7", font_size=38).to_edge(UP)
        self.play(Write(triv), run_time=0.5)
        self.wait(d[6] - 0.5)

        self.play(FadeOut(triv), FadeOut(g17), run_time=0.5)
        comp = Text("Composite: some rectangle with both sides bigger than one", font_size=26)
        self.play(Write(comp), run_time=0.5)
        self.wait(d[7] - 0.5)

        self.play(FadeOut(comp), run_time=0.5)
        mid = Text("Arrays show factor pairs visually", font_size=30)
        self.play(Write(mid), run_time=0.5)
        self.wait(d[8] - 0.5)

        self.play(FadeOut(mid), run_time=0.5)
        end = Text("More than one nontrivial rectangle implies composite", font_size=26)
        self.play(Write(end), run_time=0.5)
        self.wait(d[9] - 0.5)

        self.play(FadeOut(end), run_time=0.5)
        self.wait(0.5)
