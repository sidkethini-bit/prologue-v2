from manim import *


class FractionAreaProductScene(Scene):
    D = [8.0, 6.8, 6.65, 4.7, 6.65, 6.35, 7.17, 6.65, 5.9, 6.88]

    def construct(self):
        d = self.D
        s = 3.5
        h = s / 2

        title = Text("Fraction multiplication: area model", font_size=36, color=BLUE)
        self.play(Write(title), run_time=1.4)
        self.wait(d[0] - 1.4)

        self.play(title.animate.to_edge(UP).scale(0.75), run_time=0.5)
        square = Square(side_length=s, color=WHITE, stroke_width=3)
        square.shift(UP * 0.4)
        lbl_whole = MathTex(r"1", font_size=40).next_to(square, UL, buff=0.15)
        self.play(Create(square), Write(lbl_whole), run_time=1.05)
        cap = Text("One unit square is the whole", font_size=26).to_edge(DOWN)
        self.play(Write(cap), run_time=0.65)
        self.wait(d[1] - 1.05 - 0.65 - 0.5)

        self.play(FadeOut(cap), run_time=0.35)
        vline = Line(UP * h + UP * 0.4, DOWN * h + UP * 0.4, color=YELLOW)
        half_fill = Rectangle(
            width=s / 2,
            height=s,
            fill_color=PURPLE,
            fill_opacity=0.38,
            stroke_width=0,
        ).align_to(square, RIGHT).align_to(square, UP)
        self.play(Create(vline), FadeIn(half_fill), run_time=0.95)
        lab_half = MathTex(r"\frac{1}{2}", font_size=36, color=PURPLE).next_to(half_fill, RIGHT, buff=0.25)
        self.play(Write(lab_half), run_time=0.65)
        self.wait(d[2] - 0.95 - 0.65 - 0.35)

        note = Text("The shaded column is one half of the area", font_size=26).to_edge(DOWN)
        self.play(Write(note), run_time=0.75)
        self.wait(d[3] - 0.75)

        self.play(FadeOut(note), run_time=0.35)
        plan = Text("Take one third of that shaded half using horizontal strips", font_size=26).to_edge(DOWN)
        self.play(Write(plan), run_time=0.85)
        self.wait(d[4] - 0.85 - 0.35)

        self.play(FadeOut(plan), run_time=0.35)
        y1 = -h + s / 3
        y2 = -h + 2 * s / 3
        hline1 = Line(LEFT * h + UP * (y1 + 0.4), RIGHT * h + UP * (y1 + 0.4), color=TEAL)
        hline2 = Line(LEFT * h + UP * (y2 + 0.4), RIGHT * h + UP * (y2 + 0.4), color=TEAL)
        self.play(Create(hline1), Create(hline2), run_time=0.95)
        grid_note = Text("Two cuts make three equal rows inside the square", font_size=26).to_edge(DOWN)
        self.play(Write(grid_note), run_time=0.7)
        self.wait(d[5] - 0.95 - 0.7 - 0.35)

        self.play(FadeOut(grid_note), run_time=0.35)
        cell_h = s / 3
        cell_w = s / 2
        overlap = Rectangle(
            width=cell_w,
            height=cell_h,
            fill_color=YELLOW,
            fill_opacity=0.72,
            stroke_width=2,
            stroke_color=YELLOW,
        ).move_to(RIGHT * (h / 2) + UP * (-h + cell_h / 2 + 0.4))
        box = SurroundingRectangle(overlap, color=YELLOW, buff=0.02)
        self.play(FadeIn(overlap), Create(box), run_time=0.85)
        mid = Text("This patch is the overlap we care about", font_size=26).to_edge(DOWN)
        self.play(Write(mid), run_time=0.7)
        self.wait(d[6] - 0.85 - 0.7 - 0.35)

        self.play(FadeOut(mid), run_time=0.35)
        six_txt = Text("Six congruent cells tile the square; one is double shaded", font_size=26).to_edge(DOWN)
        self.play(Write(six_txt), run_time=0.85)
        self.play(Indicate(overlap, scale_factor=1.08), run_time=0.75)
        self.wait(d[7] - 0.85 - 0.75 - 0.35)

        self.play(FadeOut(six_txt), run_time=0.35)
        prod = MathTex(r"\frac{1}{2}\times\frac{1}{3}=\frac{1}{6}", font_size=40).to_edge(DOWN)
        self.play(Write(prod), run_time=1.05)
        self.wait(d[8] - 1.05 - 0.35)

        self.play(FadeOut(prod), run_time=0.35)
        fin = Text("The product is the area of the overlapping shaded region", font_size=28, color=BLUE)
        fin.to_edge(DOWN)
        self.play(Write(fin), run_time=0.9)
        self.wait(d[9] - 0.9 - 0.35)

        self.play(
            FadeOut(fin),
            FadeOut(title),
            FadeOut(square),
            FadeOut(lbl_whole),
            FadeOut(vline),
            FadeOut(half_fill),
            FadeOut(lab_half),
            FadeOut(hline1),
            FadeOut(hline2),
            FadeOut(overlap),
            FadeOut(box),
            run_time=0.55,
        )
        self.wait(0.5)
