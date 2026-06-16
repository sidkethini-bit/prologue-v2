from manim import *

class CompoundInterestScene(Scene):
    D = [8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 8.0]

    def construct(self):
        d = self.D

        # Seg 0: Title
        title = Text("Compound Interest", font_size=44, color=BLUE)
        sub = Text("Interest on interest", font_size=28, color=GRAY).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=0.8)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(d[0] - 1.3)

        # Seg 1: Setup - P=$1000 at 10%
        self.play(FadeOut(title), FadeOut(sub), run_time=0.5)
        setup = MathTex(r"P = \$1000, \quad r = 10\%", font_size=36, color=YELLOW).to_edge(UP, buff=0.5)
        bar0 = Rectangle(width=1.5, height=2.2, color=GREEN, fill_opacity=0.5, stroke_width=3).move_to(LEFT * 4 + DOWN * 0.3)
        lbl0 = MathTex(r"\$1000", font_size=28).next_to(bar0, DOWN, buff=0.15)
        yr0 = Text("Year 0", font_size=20, color=GRAY).next_to(lbl0, DOWN, buff=0.1)
        self.play(Write(setup), Create(bar0), Write(lbl0), FadeIn(yr0), run_time=1.0)
        self.wait(d[1] - 1.5)

        # Seg 2: Year 1 - +$100
        b1 = Rectangle(width=1.5, height=2.42, color=GREEN, fill_opacity=0.5, stroke_width=3).move_to(LEFT * 2 + DOWN * 0.19)
        lbl1 = MathTex(r"\$1100", font_size=28).next_to(b1, DOWN, buff=0.15)
        yr1 = Text("Year 1", font_size=20, color=GRAY).next_to(lbl1, DOWN, buff=0.1)
        g1 = MathTex(r"+\$100", font_size=26, color=GREEN).next_to(b1, RIGHT, buff=0.15)
        self.play(Create(b1), Write(lbl1), FadeIn(yr1), FadeIn(g1), run_time=0.8)
        self.wait(d[2] - 0.8)

        # Seg 3: Year 2 - +$110
        b2 = Rectangle(width=1.5, height=2.664, color=GREEN, fill_opacity=0.5, stroke_width=3).move_to(ORIGIN + DOWN * 0.068)
        lbl2 = MathTex(r"\$1210", font_size=28).next_to(b2, DOWN, buff=0.15)
        yr2 = Text("Year 2", font_size=20, color=GRAY).next_to(lbl2, DOWN, buff=0.1)
        g2 = MathTex(r"+\$110", font_size=26, color=GREEN).next_to(b2, RIGHT, buff=0.15)
        self.play(Create(b2), Write(lbl2), FadeIn(yr2), FadeIn(g2), run_time=0.8)
        self.wait(d[3] - 0.8)

        # Seg 4: Year 3 - +$121
        b3 = Rectangle(width=1.5, height=2.93, color=GREEN, fill_opacity=0.5, stroke_width=3).move_to(RIGHT * 2 + UP * 0.065)
        lbl3 = MathTex(r"\$1331", font_size=28).next_to(b3, DOWN, buff=0.15)
        yr3 = Text("Year 3", font_size=20, color=GRAY).next_to(lbl3, DOWN, buff=0.1)
        g3 = MathTex(r"+\$121", font_size=26, color=GREEN).next_to(b3, RIGHT, buff=0.15)
        accel = Text("Growth accelerates!", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.play(Create(b3), Write(lbl3), FadeIn(yr3), FadeIn(g3), run_time=0.7)
        self.play(FadeIn(accel), run_time=0.4)
        self.wait(d[4] - 1.1)

        # Seg 5: Why it grows faster
        self.play(FadeOut(accel), run_time=0.3)
        why = Text("Each year earns interest on previous interest", font_size=26).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(why), run_time=0.5)
        self.wait(d[5] - 0.8)

        # Seg 6: Formula
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        formula = MathTex(r"A = P(1 + r)^t", font_size=56, color=YELLOW).move_to(UP * 0.5)
        desc = Text("A = amount, P = principal, r = rate, t = time", font_size=24).to_edge(DOWN, buff=0.6)
        self.play(Write(formula), run_time=0.8)
        self.play(FadeIn(desc), run_time=0.5)
        self.wait(d[6] - 1.8)

        # Seg 7: 10-year example
        self.play(FadeOut(desc), run_time=0.3)
        result = MathTex(r"A = 1000 \times (1.1)^{10} = \$2{,}593", font_size=38, color=GREEN).next_to(formula, DOWN, buff=0.6)
        self.play(Write(result), run_time=0.8)
        self.wait(d[7] - 1.1)

        # Seg 8: Comparison
        self.play(FadeOut(formula), FadeOut(result), run_time=0.4)
        comp1 = Text("Simple interest: $1,000 + $1,000 = $2,000", font_size=28).move_to(UP * 0.8)
        comp2 = Text("Compound interest: $2,593", font_size=28, color=GREEN).move_to(ORIGIN)
        diff = Text("Extra $593 from compounding!", font_size=28, color=YELLOW).move_to(DOWN * 1.0)
        self.play(FadeIn(comp1), run_time=0.5)
        self.play(FadeIn(comp2), run_time=0.5)
        self.play(FadeIn(diff), run_time=0.5)
        self.wait(d[8] - 1.5)

        # Seg 9: Takeaway
        self.play(FadeOut(comp1), FadeOut(comp2), FadeOut(diff), run_time=0.4)
        key = Text("Key Takeaway", font_size=36, color=GOLD).move_to(UP * 0.8)
        tip = Text("Small amounts grow into large sums over time", font_size=30).move_to(DOWN * 0.2)
        self.play(Write(key), run_time=0.5)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(d[9] - 1.4 - 0.5)
        self.play(FadeOut(key), FadeOut(tip), run_time=0.5)
