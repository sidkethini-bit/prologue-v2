from manim import *


class Composition214Scene(Scene):
    D = [8.69, 8.74, 8.40, 9.03, 9.17, 8.50, 8.35, 8.55, 9.15, 8.47]

    def construct(self):
        d = self.D
        title = Text("Composition f(g(x))", font_size=40, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.6).to_edge(UP), run_time=0.65)
        xin = MathTex("x", font_size=40).shift(LEFT * 4.2)
        arr1 = Arrow(LEFT * 3.5, LEFT * 2.5, buff=0, color=BLUE)
        boxg = Rectangle(width=1.4, height=0.95, color=GREEN)
        boxg.shift(LEFT * 1.7)
        tg = MathTex("g", font_size=36).move_to(boxg)
        arr2 = Arrow(LEFT * 0.95, RIGHT * 0.05, buff=0, color=BLUE)
        boxf = Rectangle(width=1.4, height=0.95, color=YELLOW)
        boxf.shift(RIGHT * 1.0)
        tf = MathTex("f", font_size=36).move_to(boxf)
        arr3 = Arrow(RIGHT * 1.75, RIGHT * 2.85, buff=0, color=BLUE)
        out = MathTex(r"f(g(x))", font_size=32).shift(RIGHT * 3.55)
        self.play(FadeIn(xin), run_time=0.65)
        self.play(GrowFromCenter(arr1), GrowFromCenter(boxg), Write(tg), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65)

        self.play(GrowFromCenter(arr2), run_time=0.5)
        mid = MathTex(r"g(x)", font_size=32).next_to(boxg, DOWN, buff=0.45)
        self.play(Write(mid), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.5)

        self.play(FadeOut(mid), run_time=0.5)
        self.play(GrowFromCenter(boxf), Write(tf), GrowFromCenter(arr3), FadeIn(out), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.5)

        self.play(FadeOut(out), run_time=0.5)
        dom = Text("Range(g) must sit in domain(f)", font_size=26).shift(DOWN * 1.35)
        self.play(FadeIn(dom), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.5)

        self.play(FadeOut(dom), run_time=0.5)
        ordtxt = Text("f∘g ≠ g∘f in general", font_size=30).shift(DOWN * 1.35)
        self.play(Write(ordtxt), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.5)

        self.play(FadeOut(ordtxt), run_time=0.5)
        nest = MathTex(r"f(g(x)) \text{ nests inner }g\text{ inside }f", font_size=28).shift(DOWN * 1.3)
        self.play(Write(nest), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(nest), run_time=0.5)
        ex = MathTex(r"\sin(2x+1):\ \text{linear inner, sine outer}", font_size=26).shift(DOWN * 1.25)
        self.play(Write(ex), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(ex), run_time=0.5)
        chain = Text("Chain rule: derivative tracks this pipeline", font_size=26).shift(DOWN * 1.3)
        self.play(FadeIn(chain), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(chain), run_time=0.5)
        fin = Text("Think data flow: x → g → f → output", font_size=28).shift(DOWN * 1.25)
        self.play(Write(fin), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(
            FadeOut(fin),
            FadeOut(xin),
            FadeOut(arr1),
            FadeOut(boxg),
            FadeOut(tg),
            FadeOut(arr2),
            FadeOut(boxf),
            FadeOut(tf),
            FadeOut(arr3),
            FadeOut(title),
            run_time=0.5,
        )
        self.wait(0.5)
