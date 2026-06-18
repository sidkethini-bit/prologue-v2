from manim import *

class GeometricSequencesScene(Scene):
    D = [7.82, 8.95, 8.88, 8.88, 6.6, 10.48, 9.52, 8.68, 9.79, 9.26]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Geometric Sequences", font_size=44, color=BLUE)
        subtitle = Text("Multiply by the Same Ratio", font_size=28, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Concept ---
        header = Text("The Pattern", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        desc = Text("Each term is found by multiplying\nthe previous term by a fixed ratio", font_size=32, color=WHITE)
        self.play(Write(header), FadeIn(desc))
        self.wait(d[1] - 2)
        self.play(FadeOut(header), FadeOut(desc))

        # --- Segment 2: Show 2, 6, 18, 54 with ×3 ---
        header = Text("Example: Multiply by 3", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        nums = [2, 6, 18, 54]
        terms = VGroup()
        arrows = VGroup()
        for i, n in enumerate(nums):
            t = MathTex(str(n), font_size=48, color=WHITE).move_to(LEFT * 3 + RIGHT * i * 2.2)
            terms.add(t)
        for i in range(len(nums) - 1):
            a = CurvedArrow(terms[i].get_top() + UP * 0.1, terms[i + 1].get_top() + UP * 0.1, angle=-0.5, color=YELLOW)
            lbl = MathTex(r"\times 3", font_size=28, color=YELLOW).next_to(a, UP, buff=0.1)
            arrows.add(VGroup(a, lbl))
        self.play(Write(header))
        self.play(LaggedStart(*[FadeIn(t) for t in terms], lag_ratio=0.3))
        self.play(LaggedStart(*[FadeIn(a) for a in arrows], lag_ratio=0.3))
        self.wait(d[2] - 3.5)
        self.play(FadeOut(header), FadeOut(terms), FadeOut(arrows))

        # --- Segment 3: Bar chart growing ---
        header = Text("Visualizing Growth", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        bars = VGroup()
        vals = [2, 6, 18, 54]
        max_h = 4.0
        for i, v in enumerate(vals):
            h = (v / 54) * max_h
            bar = Rectangle(width=0.8, height=h, color=GREEN, fill_opacity=0.7, fill_color=GREEN)
            bar.move_to(LEFT * 2.5 + RIGHT * i * 1.8 + DOWN * (2 - h / 2))
            lbl = MathTex(str(v), font_size=28, color=WHITE).next_to(bar, UP, buff=0.1)
            bars.add(VGroup(bar, lbl))
        self.play(Write(header))
        self.play(LaggedStart(*[GrowFromEdge(b[0], DOWN) for b in bars], lag_ratio=0.3))
        self.play(*[FadeIn(b[1]) for b in bars])
        self.wait(d[3] - 3)
        self.play(FadeOut(header), FadeOut(bars))

        # --- Segment 4: Common ratio ---
        header = Text("Common Ratio", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        r_eq = MathTex(r"r = \frac{a_{n+1}}{a_n} = \frac{6}{2} = 3", font_size=42, color=YELLOW)
        desc = Text("The constant multiplier between terms", font_size=30, color=WHITE)
        desc.next_to(r_eq, DOWN, buff=0.5)
        self.play(Write(header), Write(r_eq))
        self.play(FadeIn(desc))
        self.wait(d[4] - 2.5)
        self.play(FadeOut(header), FadeOut(r_eq), FadeOut(desc))

        # --- Segment 5: General formula ---
        header = Text("The Formula", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        formula = MathTex(r"a_n = a_1 \cdot r^{n-1}", font_size=52, color=YELLOW)
        ex = MathTex(r"a_4 = 2 \cdot 3^{3} = 2 \cdot 27 = 54", font_size=36, color=GREEN)
        ex.next_to(formula, DOWN, buff=0.6)
        self.play(Write(header), Write(formula))
        self.play(Write(ex))
        self.wait(d[5] - 3)
        self.play(FadeOut(header), FadeOut(formula), FadeOut(ex))

        # --- Segment 6: Shrinking example ---
        header = Text("Shrinking: r = 0.5", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        nums2 = [16, 8, 4, 2, 1]
        terms2 = VGroup()
        for i, n in enumerate(nums2):
            t = MathTex(str(n), font_size=44, color=WHITE).move_to(LEFT * 3.5 + RIGHT * i * 1.8)
            terms2.add(t)
        arrows2 = VGroup()
        for i in range(len(nums2) - 1):
            a = Arrow(terms2[i].get_right(), terms2[i + 1].get_left(), color=RED, buff=0.15, stroke_width=2)
            arrows2.add(a)
        self.play(Write(header))
        self.play(LaggedStart(*[FadeIn(t) for t in terms2], lag_ratio=0.2))
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows2], lag_ratio=0.2))
        self.wait(d[6] - 3)
        self.play(FadeOut(header), FadeOut(terms2), FadeOut(arrows2))

        # --- Segment 7: Bars getting smaller ---
        header = Text("Decaying Bars", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        bars2 = VGroup()
        vals2 = [16, 8, 4, 2, 1]
        for i, v in enumerate(vals2):
            h = (v / 16) * 3.5
            bar = Rectangle(width=0.7, height=h, color=RED, fill_opacity=0.7, fill_color=RED_D)
            bar.move_to(LEFT * 3 + RIGHT * i * 1.6 + DOWN * (2 - h / 2))
            lbl = MathTex(str(v), font_size=26, color=WHITE).next_to(bar, UP, buff=0.1)
            bars2.add(VGroup(bar, lbl))
        self.play(Write(header))
        self.play(LaggedStart(*[GrowFromEdge(b[0], DOWN) for b in bars2], lag_ratio=0.2))
        self.play(*[FadeIn(b[1]) for b in bars2])
        self.wait(d[7] - 3)
        self.play(FadeOut(header), FadeOut(bars2))

        # --- Segment 8: Exponential vs linear ---
        header = Text("Exponential vs Linear", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        line1 = Text("Linear: add the same amount", font_size=30, color=WHITE)
        line2 = Text("2, 5, 8, 11, 14 ...  (+3 each time)", font_size=28, color=GREY)
        line3 = Text("Geometric: multiply by the same ratio", font_size=30, color=YELLOW)
        line4 = Text("2, 6, 18, 54, 162 ...  (x3 each time)", font_size=28, color=GREEN)
        VGroup(line1, line2, line3, line4).arrange(DOWN, buff=0.4)
        self.play(Write(header))
        self.play(FadeIn(line1), FadeIn(line2))
        self.play(FadeIn(line3), FadeIn(line4))
        self.wait(d[8] - 3)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2), FadeOut(line3), FadeOut(line4))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("Geometric sequences multiply\nby a constant ratio each step", font_size=36, color=GOLD)
        sub = MathTex(r"a_n = a_1 \cdot r^{n-1}", font_size=38, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
