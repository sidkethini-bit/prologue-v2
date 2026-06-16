from manim import *

class ProofByContradictionScene(Scene):
    D = [8.01, 8.25, 6.33, 7.36, 8.71, 8.64, 5.78, 8.23, 9.19, 8.04]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Proof by Contradiction", font_size=44, color=BLUE)
        subtitle = Text("Assume the Opposite, Find a Paradox", font_size=28, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Want to prove P ---
        header = Text("The Strategy", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        goal = Text("We want to prove statement P", font_size=34, color=WHITE)
        self.play(Write(header), FadeIn(goal))
        self.wait(d[1] - 2)
        self.play(FadeOut(header), FadeOut(goal))

        # --- Segment 2: Assume ¬P ---
        header = Text("Step 1: Assume the Opposite", font_size=38, color=RED).to_edge(UP, buff=0.5)
        assume = MathTex(r"\text{Assume } \neg P", font_size=48, color=RED)
        desc = Text("Suppose P is FALSE", font_size=30, color=WHITE)
        desc.next_to(assume, DOWN, buff=0.5)
        self.play(Write(header), Write(assume))
        self.play(FadeIn(desc))
        self.wait(d[2] - 2.5)
        self.play(FadeOut(header), FadeOut(assume), FadeOut(desc))

        # --- Segment 3: Follow logic ---
        header = Text("Step 2: Follow the Logic", font_size=38, color=YELLOW).to_edge(UP, buff=0.5)
        line1 = Text("Use logical reasoning from our", font_size=30, color=WHITE)
        line2 = Text("assumption to derive consequences", font_size=30, color=WHITE)
        VGroup(line1, line2).arrange(DOWN, buff=0.3)
        self.play(Write(header), FadeIn(line1), FadeIn(line2))
        self.wait(d[3] - 2)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2))

        # --- Segment 4: Reach contradiction ---
        header = Text("Step 3: Contradiction!", font_size=40, color=RED).to_edge(UP, buff=0.5)
        lightning = Text("CONTRADICTION", font_size=48, color=RED)
        desc = Text("We reach something impossible!", font_size=30, color=YELLOW)
        desc.next_to(lightning, DOWN, buff=0.5)
        self.play(Write(header))
        self.play(FadeIn(lightning, scale=1.5))
        self.play(FadeIn(desc))
        self.wait(d[4] - 3)
        self.play(FadeOut(header), FadeOut(lightning), FadeOut(desc))

        # --- Segment 5: Therefore P is true ---
        header = Text("Therefore...", font_size=40, color=GREEN).to_edge(UP, buff=0.5)
        line1 = Text("Our assumption was WRONG", font_size=32, color=RED)
        line2 = Text("So P must be TRUE", font_size=36, color=GREEN)
        line2.next_to(line1, DOWN, buff=0.5)
        self.play(Write(header))
        self.play(FadeIn(line1))
        self.play(FadeIn(line2))
        self.wait(d[5] - 3)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2))

        # --- Segment 6: Classic example setup ---
        header = Text("Classic Example", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        claim = MathTex(r"\sqrt{2} \text{ is irrational}", font_size=44, color=YELLOW)
        step = Text("Assume the opposite:", font_size=30, color=WHITE)
        step.next_to(claim, DOWN, buff=0.4)
        opp = MathTex(r"\sqrt{2} = \frac{a}{b} \text{ in lowest terms}", font_size=36, color=RED)
        opp.next_to(step, DOWN, buff=0.4)
        self.play(Write(header), Write(claim))
        self.play(FadeIn(step))
        self.play(Write(opp))
        self.wait(d[6] - 3.5)
        self.play(FadeOut(header), FadeOut(claim), FadeOut(step), FadeOut(opp))

        # --- Segment 7: Derive contradiction ---
        header = Text("Following the Logic...", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        s1 = MathTex(r"2 = \frac{a^2}{b^2} \implies a^2 = 2b^2", font_size=34, color=WHITE)
        s2 = Text("So a is even, write a = 2k", font_size=28, color=YELLOW)
        s2.next_to(s1, DOWN, buff=0.4)
        s3 = MathTex(r"4k^2 = 2b^2 \implies b^2 = 2k^2", font_size=34, color=WHITE)
        s3.next_to(s2, DOWN, buff=0.4)
        s4 = Text("So b is also even!", font_size=28, color=RED)
        s4.next_to(s3, DOWN, buff=0.4)
        self.play(Write(header))
        self.play(Write(s1))
        self.play(FadeIn(s2))
        self.play(Write(s3))
        self.play(FadeIn(s4))
        self.wait(d[7] - 4)
        self.play(FadeOut(header), FadeOut(s1), FadeOut(s2), FadeOut(s3), FadeOut(s4))

        # --- Segment 8: Contradiction found ---
        header = Text("Contradiction Found!", font_size=40, color=RED).to_edge(UP, buff=0.5)
        line1 = Text("Both a and b are even", font_size=32, color=RED)
        line2 = Text("But we said a/b was in lowest terms!", font_size=32, color=RED)
        line2.next_to(line1, DOWN, buff=0.4)
        line3 = MathTex(r"\therefore\; \sqrt{2} \text{ is irrational } \checkmark", font_size=38, color=GREEN)
        line3.next_to(line2, DOWN, buff=0.6)
        self.play(Write(header))
        self.play(FadeIn(line1), FadeIn(line2))
        self.play(Write(line3))
        self.wait(d[8] - 3)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2), FadeOut(line3))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("Proof by contradiction assumes\nthe opposite and finds a paradox", font_size=36, color=GOLD)
        sub = Text("If the opposite leads to impossibility, the original must be true", font_size=24, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
