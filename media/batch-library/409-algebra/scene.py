from manim import *


class FunctionNotationScene(Scene):
    D = [6.35, 6.87, 6.42, 5.82, 5.67, 7.17, 5.6, 5.67, 5.97, 6.12]

    def construct(self):
        d = self.D
        fs = 30

        h = Text("Function notation f(x)", font_size=fs + 8)
        self.play(Write(h), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(FadeOut(h), run_time=0.55)
        box = Rectangle(width=1.8, height=1.1, color=BLUE, fill_opacity=0.2)
        fx = Text("f", font_size=fs + 20).move_to(box.get_center())
        x_in = MathTex(r"x", font_size=fs + 18).shift(LEFT * 2.5)
        out = MathTex(r"f(x)", font_size=fs + 12).shift(RIGHT * 2.5)
        a1 = Arrow(x_in.get_right(), box.get_left(), buff=0.1)
        a2 = Arrow(box.get_right(), out.get_left(), buff=0.1)
        self.play(Create(box), FadeIn(fx), run_time=0.65)
        self.play(Create(a1), GrowFromCenter(x_in), run_time=0.65)
        self.play(Create(a2), FadeIn(out), run_time=0.65)
        self.wait(d[1] - 0.65 * 3 - 0.55)

        self.play(FadeOut(out), FadeOut(a2), run_time=0.55)
        rule = MathTex(r"f(x) = 2x + 1", font_size=fs + 14).to_edge(UP)
        self.play(Write(rule), run_time=0.75)
        self.wait(d[2] - 0.75 - 0.55)

        self.play(x_in.animate.shift(RIGHT * 0.2), run_time=0.55)
        x3 = MathTex(r"x=3", font_size=fs + 10).move_to(x_in.get_center())
        self.play(ReplacementTransform(x_in, x3), run_time=0.65)
        o7 = MathTex(r"f(3)=7", font_size=fs + 12).shift(RIGHT * 2.5)
        a2b = Arrow(box.get_right(), o7.get_left(), buff=0.1)
        self.play(Create(a2b), FadeIn(o7), run_time=0.65)
        self.wait(d[3] - 0.55 - 0.65 - 0.65 - 0.55)

        self.play(FadeOut(o7), FadeOut(a2b), run_time=0.55)
        xm = MathTex(r"x=-1", font_size=fs + 10).move_to(x3.get_center())
        self.play(ReplacementTransform(x3, xm), run_time=0.65)
        om = MathTex(r"f(-1)=-1", font_size=fs + 12).shift(RIGHT * 2.5)
        a2c = Arrow(box.get_right(), om.get_left(), buff=0.1)
        self.play(Create(a2c), FadeIn(om), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.65 - 0.55)

        self.play(FadeOut(om), FadeOut(a2c), run_time=0.55)
        note = Text("f names the rule; x is a placeholder", font_size=26).to_edge(DOWN)
        self.play(FadeIn(note), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.55)

        self.play(FadeOut(note), run_time=0.55)
        d2 = Dot(LEFT * 3 + DOWN * 0.8, color=YELLOW)
        d3 = Dot(LEFT * 1.5 + DOWN * 0.8, color=YELLOW)
        arr_i = VGroup(
            Arrow(LEFT * 3.3 + DOWN * 0.8, box.get_left() + DOWN * 0.35, buff=0.05),
            Arrow(LEFT * 1.7 + DOWN * 0.8, box.get_left() + DOWN * 0.1, buff=0.05),
        )
        self.play(GrowFromCenter(d2), GrowFromCenter(d3), run_time=0.55)
        self.play(Create(arr_i), run_time=0.65)
        self.wait(d[6] - 0.55 - 0.65 - 0.55)

        self.play(FadeOut(d2), FadeOut(d3), FadeOut(arr_i), run_time=0.55)
        outs = MathTex(r"f(x_1),\ f(x_2)", font_size=32).shift(RIGHT * 2.8 + DOWN * 0.2)
        a_out = Arrow(box.get_right() + DOWN * 0.15, outs.get_left(), buff=0.1)
        self.play(Create(a_out), FadeIn(outs), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.55)

        self.play(FadeOut(outs), FadeOut(a_out), run_time=0.55)
        sep = Text("Rule f is fixed; numbers you plug in change", font_size=26)
        self.play(Write(sep), run_time=0.75)
        self.wait(d[8] - 0.75 - 0.55)

        self.play(FadeOut(sep), run_time=0.55)
        fin = Text("f(x) opens the door to composition & graphs", font_size=28)
        self.play(Write(fin), run_time=0.75)
        self.wait(d[9] - 0.75 - 0.55)

        self.play(
            FadeOut(fin), FadeOut(rule), FadeOut(xm), FadeOut(box), FadeOut(fx), FadeOut(a1), run_time=0.55
        )
        self.wait(0.5)
