from manim import *

class DirectProofScene(Scene):
    D = [7.48, 7.7, 6.93, 9.76, 8.04, 5.66, 9.28, 7.84, 9.43, 9.45]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Direct Proof", font_size=44, color=BLUE)
        subtitle = Text("Step by Step to the Conclusion", font_size=28, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: What is direct proof ---
        header = Text("What Is a Direct Proof?", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        line1 = Text("Start with a true hypothesis", font_size=32, color=WHITE)
        line2 = Text("Use logical steps to reach", font_size=32, color=WHITE)
        line3 = Text("the desired conclusion", font_size=32, color=YELLOW)
        VGroup(line1, line2, line3).arrange(DOWN, buff=0.4)
        self.play(Write(header))
        self.play(FadeIn(line1), FadeIn(line2), FadeIn(line3))
        self.wait(d[1] - 2.5)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2), FadeOut(line3))

        # --- Segment 2: Hypothesis P ---
        header = Text("Start: Hypothesis", font_size=40, color=GREEN).to_edge(UP, buff=0.5)
        p_box = RoundedRectangle(width=4, height=1.2, color=GREEN, fill_opacity=0.2, corner_radius=0.2)
        p_lbl = Text("Assume P is true", font_size=32, color=GREEN).move_to(p_box)
        self.play(Write(header), FadeIn(p_box), Write(p_lbl))
        self.wait(d[2] - 2)
        self.play(FadeOut(header), FadeOut(p_box), FadeOut(p_lbl))

        # --- Segment 3: Chain of implications ---
        header = Text("Chain of Logic", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        steps = ["P", "Q_1", "Q_2", "Q_3", "C"]
        boxes = VGroup()
        arrows = VGroup()
        for i, s in enumerate(steps):
            color = GREEN if i == 0 else (YELLOW if i < 4 else BLUE)
            box = RoundedRectangle(width=1.5, height=0.8, color=color, fill_opacity=0.2, corner_radius=0.15)
            box.move_to(LEFT * 4 + RIGHT * i * 2.1)
            lbl = MathTex(s, font_size=32, color=color).move_to(box)
            boxes.add(VGroup(box, lbl))
        for i in range(len(steps) - 1):
            arr = Arrow(boxes[i][0].get_right(), boxes[i + 1][0].get_left(), color=WHITE, buff=0.1, stroke_width=2)
            arrows.add(arr)
        self.play(Write(header))
        self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.2))
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2))
        self.wait(d[3] - 3.5)
        self.play(FadeOut(header), FadeOut(boxes), FadeOut(arrows))

        # --- Segment 4: Example hypothesis ---
        header = Text("Example: Even Squares", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        claim = Text("If n is even, then n squared is even", font_size=30, color=WHITE)
        step1 = Text("Assume n is even", font_size=30, color=GREEN)
        step1.next_to(claim, DOWN, buff=0.6)
        self.play(Write(header), FadeIn(claim))
        self.play(FadeIn(step1))
        self.wait(d[4] - 2.5)

        # --- Segment 5: n = 2k ---
        step2 = MathTex(r"n = 2k \quad \text{for some integer } k", font_size=36, color=YELLOW)
        step2.next_to(step1, DOWN, buff=0.5)
        self.play(Write(step2))
        self.wait(d[5] - 1.5)

        # --- Segment 6: n² = 4k² ---
        step3 = MathTex(r"n^2 = (2k)^2 = 4k^2 = 2(2k^2)", font_size=36, color=YELLOW)
        step3.next_to(step2, DOWN, buff=0.5)
        self.play(Write(step3))
        self.wait(d[6] - 1.5)

        # --- Segment 7: Conclusion ---
        conclusion = Text("Therefore n squared is even!", font_size=32, color=GREEN)
        conclusion.next_to(step3, DOWN, buff=0.5)
        self.play(Write(conclusion))
        self.wait(d[7] - 1.5)
        self.play(FadeOut(header), FadeOut(claim), FadeOut(step1), FadeOut(step2), FadeOut(step3), FadeOut(conclusion))

        # --- Segment 8: Highlight the chain ---
        header = Text("The Power of Direct Proof", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        line1 = Text("No tricks, no detours", font_size=32, color=WHITE)
        line2 = Text("Just a straight path from P to Q", font_size=32, color=YELLOW)
        line2.next_to(line1, DOWN, buff=0.5)
        line3 = Text("The most natural proof technique", font_size=28, color=GREEN)
        line3.next_to(line2, DOWN, buff=0.5)
        self.play(Write(header))
        self.play(FadeIn(line1), FadeIn(line2))
        self.play(FadeIn(line3))
        self.wait(d[8] - 3)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2), FadeOut(line3))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("A direct proof builds a logical chain\nfrom hypothesis to conclusion", font_size=36, color=GOLD)
        sub = Text("Assume P, apply logic, arrive at Q", font_size=28, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
