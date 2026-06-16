from manim import *


class SimplifyFractionGCFScene(Scene):
    D = [9.19, 8.39, 6.63, 8.04, 8.75, 8.31, 5.75, 7.51, 7.16, 6.63]

    def construct(self):
        d = self.D

        # Segment 0: Title
        title = Text("Simplifying Fractions", font_size=42, color=BLUE)
        sub = Text("Using the Greatest Common Factor", font_size=26, color=GRAY).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=0.8)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(d[0] - 1.3)

        # Segment 1: Show starting fraction 8/12
        self.play(FadeOut(title), FadeOut(sub), run_time=0.5)
        frac = MathTex(r"\frac{8}{12}", font_size=120).move_to(ORIGIN)
        prompt = Text("Can we write this simpler?", font_size=28).to_edge(DOWN, buff=0.6)
        self.play(Write(frac), run_time=0.8)
        self.play(FadeIn(prompt), run_time=0.5)
        self.wait(d[1] - 1.8)

        # Segment 2: Find GCF
        self.play(FadeOut(prompt), run_time=0.4)
        gcf_text = Text("Find the GCF of 8 and 12", font_size=28, color=YELLOW).to_edge(DOWN, buff=0.6)
        factors_8 = MathTex(r"8 = 1, 2, 4, 8", font_size=28).move_to(LEFT * 3 + DOWN * 2)
        factors_12 = MathTex(r"12 = 1, 2, 4, 6, 12", font_size=28).move_to(RIGHT * 3 + DOWN * 2)
        self.play(Write(gcf_text), run_time=0.5)
        self.play(FadeIn(factors_8), FadeIn(factors_12), run_time=0.7)
        gcf_result = Text("GCF = 4", font_size=34, color=YELLOW).next_to(gcf_text, UP, buff=0.3)
        self.play(Write(gcf_result), run_time=0.5)
        self.wait(d[2] - 2.1)

        # Segment 3: Divide numerator
        self.play(FadeOut(factors_8), FadeOut(factors_12), FadeOut(gcf_text), FadeOut(gcf_result), run_time=0.4)
        arrow_top = Arrow(UP * 0.3 + RIGHT * 1.5, UP * 0.3 + RIGHT * 3.5, color=GREEN, buff=0.1)
        div_top = MathTex(r"8 \div 4 = 2", font_size=34, color=GREEN).next_to(arrow_top, RIGHT, buff=0.2)
        self.play(GrowArrow(arrow_top), Write(div_top), run_time=0.8)
        self.wait(d[3] - 0.8)

        # Segment 4: Divide denominator
        arrow_bot = Arrow(DOWN * 0.5 + RIGHT * 1.5, DOWN * 0.5 + RIGHT * 3.5, color=TEAL, buff=0.1)
        div_bot = MathTex(r"12 \div 4 = 3", font_size=34, color=TEAL).next_to(arrow_bot, RIGHT, buff=0.2)
        self.play(GrowArrow(arrow_bot), Write(div_bot), run_time=0.8)
        self.wait(d[4] - 0.8)

        # Segment 5: Transform to result
        self.play(FadeOut(arrow_top), FadeOut(div_top), FadeOut(arrow_bot), FadeOut(div_bot), run_time=0.4)
        frac2 = MathTex(r"\frac{2}{3}", font_size=120).move_to(ORIGIN)
        self.play(Transform(frac, frac2), run_time=1.0)
        equals = MathTex(r"\frac{8}{12} = \frac{2}{3}", font_size=60).to_edge(DOWN, buff=0.6)
        self.play(Write(equals), run_time=0.7)
        self.wait(d[5] - 2.1)

        # Segment 6: Verify simplified
        check = Text("GCF(2, 3) = 1", font_size=30, color=GREEN).to_edge(UP, buff=0.8)
        done = Text("Fully simplified!", font_size=30, color=GREEN).next_to(check, DOWN, buff=0.2)
        self.play(FadeIn(check), run_time=0.5)
        self.play(FadeIn(done), run_time=0.5)
        self.wait(d[6] - 1.0)

        # Segment 7: General rule
        self.play(FadeOut(frac), FadeOut(equals), FadeOut(check), FadeOut(done), run_time=0.5)
        rule = MathTex(r"\frac{a}{b} \div \frac{\text{GCF}}{\text{GCF}} = \text{simplest form}", font_size=40).move_to(UP * 0.5)
        note = Text("Divide top and bottom by the same number", font_size=26).to_edge(DOWN, buff=0.6)
        self.play(Write(rule), run_time=0.8)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(d[7] - 1.8)

        # Segment 8: Second example quick
        self.play(FadeOut(rule), FadeOut(note), run_time=0.4)
        ex2 = MathTex(r"\frac{15}{25}", font_size=80).move_to(LEFT * 2.5)
        arrow_ex = MathTex(r"\xrightarrow{\div 5}", font_size=40).move_to(ORIGIN)
        ex2r = MathTex(r"\frac{3}{5}", font_size=80).move_to(RIGHT * 2.5)
        self.play(Write(ex2), run_time=0.5)
        self.play(Write(arrow_ex), run_time=0.4)
        self.play(Write(ex2r), run_time=0.5)
        self.wait(d[8] - 1.8)

        # Segment 9: Takeaway
        self.play(FadeOut(ex2), FadeOut(arrow_ex), FadeOut(ex2r), run_time=0.4)
        key = Text("Key Takeaway", font_size=36, color=GOLD).move_to(UP * 1)
        tip = Text("Find the GCF, divide both parts, done!", font_size=30).move_to(DOWN * 0.2)
        self.play(Write(key), run_time=0.5)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(d[9] - 1.4 - 0.5)
        self.play(FadeOut(key), FadeOut(tip), run_time=0.5)
