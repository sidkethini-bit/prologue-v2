from manim import *


class QuotientAsProductScene(Scene):
    D = [5.33, 5.43, 4.35, 6.65, 6.77, 5.67, 6.51, 6.31, 6.39, 6.41]

    def construct(self):
        d = self.D
        sil = 0.55

        # seg 0
        t0 = Text("Quotient from a product", font_size=40, color=GOLD).to_edge(UP, buff=0.35)
        q0 = MathTex(r"\frac{f}{g}", font_size=48, color=WHITE).next_to(t0, DOWN, buff=0.4)
        self.play(Write(t0), run_time=0.9)
        self.play(Write(q0), run_time=1.0)
        self.wait(max(0.05, d[0] - 1.9 - sil))
        self.play(FadeOut(t0), FadeOut(q0), run_time=sil)

        # seg 1 rewrite
        cap1 = Text("Rewrite as f times one over g", font_size=30, color=WHITE).to_edge(DOWN, buff=0.3)
        row1 = MathTex(r"\frac{f}{g} = f \cdot \frac{1}{g}", font_size=44, color=BLUE).move_to(UP * 0.35)
        self.play(Write(cap1), Write(row1), run_time=1.6)
        self.wait(max(0.05, d[1] - 1.6 - sil))
        self.play(FadeOut(cap1), run_time=sil)

        # seg 2 product rule
        cap2 = Text("Apply the product rule to that product", font_size=28, color=GREEN).to_edge(DOWN, buff=0.3)
        self.play(Write(cap2), run_time=1.0)
        self.wait(max(0.05, d[2] - 1.0 - sil))
        self.play(FadeOut(cap2), run_time=sil)

        # seg 3 reciprocal derivative
        cap3 = Text("Derivative of one over g uses the chain rule", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.28)
        rec = MathTex(r"\left(\frac{1}{g}\right)' = -\frac{g'}{g^2}", font_size=38, color=YELLOW).move_to(DOWN * 1.05)
        self.play(Write(cap3), Write(rec), run_time=1.7)
        self.wait(max(0.05, d[3] - 1.7 - sil))
        self.play(FadeOut(cap3), FadeOut(rec), run_time=sil)

        # seg 4 combine
        cap4 = Text("Merge over a common denominator", font_size=28, color=WHITE).to_edge(DOWN, buff=0.3)
        mid = MathTex(r"f'\cdot\frac{1}{g} + f\cdot\left(-\frac{g'}{g^2}\right)", font_size=32, color=WHITE).move_to(UP * 1.55)
        self.play(Write(cap4), Write(mid), run_time=1.8)
        self.wait(max(0.05, d[4] - 1.8 - sil))
        self.play(FadeOut(cap4), FadeOut(mid), run_time=sil)

        # seg 5 quotient rule
        cap5 = Text("Classic quotient rule form", font_size=28, color=GOLD).to_edge(DOWN, buff=0.3)
        quot = MathTex(r"\left(\frac{f}{g}\right)' = \frac{f'g - fg'}{g^2}", font_size=36, color=GOLD).move_to(UP * 0.2)
        self.play(Write(cap5), Write(quot), run_time=1.8)
        self.wait(max(0.05, d[5] - 1.8 - sil))
        self.play(FadeOut(cap5), run_time=sil)

        # seg 6 numerator mnemonic
        cap6 = Text("Numerator: f prime g minus f g prime", font_size=28, color=TEAL).to_edge(DOWN, buff=0.3)
        self.play(Write(cap6), Indicate(quot, scale_factor=1.03), run_time=1.4)
        self.wait(max(0.05, d[6] - 1.4 - sil))
        self.play(FadeOut(cap6), run_time=sil)

        # seg 7 denominator
        cap7 = Text("Denominator: g squared", font_size=30, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap7), Indicate(quot, scale_factor=1.03), run_time=1.3)
        self.wait(max(0.05, d[7] - 1.3 - sil))
        self.play(FadeOut(cap7), run_time=sil)

        # seg 8 unify
        cap8 = Text("Quotient thinking = product plus reciprocal", font_size=26, color=BLUE).to_edge(DOWN, buff=0.28)
        self.play(Write(cap8), run_time=1.2)
        self.wait(max(0.05, d[8] - 1.2 - sil))
        self.play(FadeOut(cap8), run_time=sil)

        # seg 9
        fin = Text("When stuck, switch to f times g inverse", font_size=28, color=GOLD).move_to(DOWN * 2.25)
        self.play(Write(fin), run_time=1.2)
        self.wait(max(0.05, d[9] - 1.2 - 1.0 - 0.5))
        self.play(FadeOut(fin), FadeOut(row1), FadeOut(quot), run_time=1.0)
        self.wait(0.5)
