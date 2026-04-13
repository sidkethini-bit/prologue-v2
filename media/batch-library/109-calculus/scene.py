from manim import *


class ChainRuleLayersScene(Scene):
    D = [5.69, 6.27, 6.77, 5.45, 6.12, 8.86, 5.98, 7.03, 7.03, 6.29]

    def construct(self):
        d = self.D
        sil = 0.55

        # seg 0
        t0 = Text("Chain rule: nested functions", font_size=40, color=GOLD).to_edge(UP, buff=0.35)
        m0 = MathTex(r"y = f(g(x))", font_size=40, color=WHITE).next_to(t0, DOWN, buff=0.35)
        self.play(Write(t0), run_time=0.9)
        self.play(Write(m0), run_time=1.0)
        self.wait(max(0.05, d[0] - 1.9 - sil))
        self.play(FadeOut(t0), FadeOut(m0), run_time=sil)

        # inner / outer boxes
        inner = Rectangle(width=2.8, height=1.1, color=BLUE, stroke_width=3).shift(LEFT * 0.2 + DOWN * 0.15)
        outer = Rectangle(width=4.2, height=2.0, color=GREEN, stroke_width=3).shift(LEFT * 0.2 + DOWN * 0.15)
        tx = MathTex(r"g(x)", font_size=36, color=BLUE).move_to(inner.get_center())
        tu = MathTex(r"u", font_size=32, color=YELLOW).next_to(inner, UP, buff=0.35)
        tf = MathTex(r"f", font_size=36, color=GREEN).move_to(outer.get_center() + UP * 0.35)

        # seg 1
        cap1 = Text("Inner g feeds the outer f", font_size=28, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Create(outer), Create(inner), Write(tx), Write(tu), Write(tf), Write(cap1), run_time=2.0)
        self.wait(max(0.05, d[1] - 2.0 - sil))
        self.play(FadeOut(cap1), run_time=sil)

        # seg 2
        cap2 = Text("Outer sensitivity: how f changes with u", font_size=26, color=GREEN).to_edge(DOWN, buff=0.3)
        arr_o = Arrow(outer.get_right() + RIGHT * 0.1 + UP * 0.2, outer.get_right() + RIGHT * 1.15 + UP * 0.2, color=GREEN, buff=0)
        lab_o = MathTex(r"f'(u)", font_size=34, color=GREEN).next_to(arr_o, UP, buff=0.1)
        self.play(Write(cap2), GrowFromCenter(arr_o), Write(lab_o), run_time=1.5)
        self.wait(max(0.05, d[2] - 1.5 - sil))
        self.play(FadeOut(cap2), FadeOut(arr_o), FadeOut(lab_o), run_time=sil)

        # seg 3
        cap3 = Text("Inner sensitivity: how u changes with x", font_size=26, color=BLUE).to_edge(DOWN, buff=0.3)
        arr_i = Arrow(inner.get_bottom() + DOWN * 0.15, inner.get_bottom() + DOWN * 1.0, color=BLUE, buff=0)
        lab_i = MathTex(r"g'(x)", font_size=34, color=BLUE).next_to(arr_i, RIGHT, buff=0.1)
        self.play(Write(cap3), GrowFromCenter(arr_i), Write(lab_i), run_time=1.5)
        self.wait(max(0.05, d[3] - 1.5 - sil))
        self.play(FadeOut(cap3), FadeOut(arr_i), FadeOut(lab_i), run_time=sil)

        # seg 4 multiply
        cap4 = Text("Multiply the two factors for the full rate", font_size=28, color=GOLD).to_edge(DOWN, buff=0.3)
        prod = MathTex(r"f'(u)\cdot g'(x)", font_size=40, color=GOLD).move_to(DOWN * 2.15)
        self.play(Write(cap4), Write(prod), run_time=1.5)
        self.wait(max(0.05, d[4] - 1.5 - sil))
        self.play(FadeOut(cap4), FadeOut(prod), run_time=sil)

        # seg 5 symbolic chain
        cap5 = MathTex(r"\frac{dy}{dx} = \frac{dy}{du}\cdot\frac{du}{dx}", font_size=36, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap5), run_time=1.4)
        self.wait(max(0.05, d[5] - 1.4 - sil))
        self.play(FadeOut(cap5), run_time=sil)

        # seg 6 peel outer
        cap6 = Text("Each derivative tracks one layer", font_size=28, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap6), run_time=1.0)
        self.play(FadeOut(outer), FadeOut(tf), run_time=0.8)
        self.wait(max(0.05, d[6] - 1.8 - sil))
        self.play(FadeOut(cap6), run_time=sil)

        # seg 7 longer chains
        cap7 = Text("Longer nests mean more multiplied factors", font_size=26, color=TEAL).to_edge(DOWN, buff=0.3)
        longf = MathTex(r"f'(g(h(x)))\cdot g'(h(x))\cdot h'(x)", font_size=30, color=TEAL).move_to(UP * 2.2)
        self.play(Write(cap7), Write(longf), run_time=1.8)
        self.wait(max(0.05, d[7] - 1.8 - sil))
        self.play(FadeOut(cap7), FadeOut(longf), run_time=sil)

        # seg 8 mnemonic
        cap8 = Text("Peel outside-in like unwrapping boxes", font_size=28, color=GOLD).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(outer), FadeIn(tf), run_time=0.8)
        self.play(Write(cap8), run_time=1.0)
        self.wait(max(0.05, d[8] - 1.8 - sil))
        self.play(FadeOut(cap8), run_time=sil)

        # seg 9
        fin = Text("Set u = inner, then differentiate inside and out", font_size=28, color=GOLD).move_to(UP * 2.45)
        self.play(Write(fin), run_time=1.2)
        self.wait(max(0.05, d[9] - 1.2 - 1.0 - 0.5))
        self.play(
            FadeOut(fin),
            FadeOut(outer),
            FadeOut(inner),
            FadeOut(tx),
            FadeOut(tu),
            FadeOut(tf),
            run_time=1.0,
        )
        self.wait(0.5)
