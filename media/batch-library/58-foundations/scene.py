from manim import *

class CardinalityPairingScene(Scene):
    D = [8.54, 9.4, 9.04, 8.92, 9.31, 7.03, 8.04, 9.28, 8.04, 9.52]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Cardinality of Sets", font_size=44, color=BLUE)
        subtitle = Text("Counting Finite and Infinite", font_size=28, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Finite set ---
        header = Text("A Finite Set", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        s = MathTex(r"A = \{a, b, c\}", font_size=48, color=WHITE)
        count = Text("Count: 3 elements", font_size=32, color=GREEN)
        count.next_to(s, DOWN, buff=0.5)
        self.play(Write(header), Write(s))
        self.play(FadeIn(count))
        self.wait(d[1] - 2.5)
        self.play(FadeOut(header), FadeOut(s), FadeOut(count))

        # --- Segment 2: Infinite set ---
        header = Text("An Infinite Set", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        s = MathTex(r"\mathbb{N} = \{1, 2, 3, 4, \ldots\}", font_size=44, color=WHITE)
        desc = Text("Goes on forever!", font_size=32, color=YELLOW)
        desc.next_to(s, DOWN, buff=0.5)
        self.play(Write(header), Write(s))
        self.play(FadeIn(desc))
        self.wait(d[2] - 2.5)
        self.play(FadeOut(header), FadeOut(s), FadeOut(desc))

        # --- Segment 3: Cardinality notation ---
        header = Text("Cardinality", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        card = MathTex(r"|A|", font_size=52, color=YELLOW)
        desc = Text("The number of elements in a set", font_size=32, color=WHITE)
        desc.next_to(card, DOWN, buff=0.5)
        ex = MathTex(r"|A| = |\{a, b, c\}| = 3", font_size=38, color=GREEN)
        ex.next_to(desc, DOWN, buff=0.5)
        self.play(Write(header), Write(card))
        self.play(FadeIn(desc))
        self.play(Write(ex))
        self.wait(d[3] - 3.5)
        self.play(FadeOut(header), FadeOut(card), FadeOut(desc), FadeOut(ex))

        # --- Segment 4: Pairing elements ---
        header = Text("One-to-One Pairing", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        set_a = VGroup(*[
            Text(x, font_size=32, color=YELLOW) for x in ["a", "b", "c"]
        ]).arrange(DOWN, buff=0.5).move_to(LEFT * 3)
        set_b = VGroup(*[
            Text(x, font_size=32, color=GREEN) for x in ["1", "2", "3"]
        ]).arrange(DOWN, buff=0.5).move_to(RIGHT * 3)
        la = Text("Set A", font_size=28, color=YELLOW).next_to(set_a, UP, buff=0.3)
        lb = Text("Set B", font_size=28, color=GREEN).next_to(set_b, UP, buff=0.3)
        self.play(Write(header), FadeIn(set_a), FadeIn(set_b), FadeIn(la), FadeIn(lb))
        self.wait(d[4] - 2)

        # --- Segment 5: Draw arrows ---
        arrows = VGroup()
        for i in range(3):
            arr = Arrow(set_a[i].get_right(), set_b[i].get_left(), color=WHITE, buff=0.2, stroke_width=2)
            arrows.add(arr)
        match = Text("Each element has exactly one partner", font_size=28, color=WHITE).to_edge(DOWN, buff=0.5)
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.3))
        self.play(Write(match))
        self.wait(d[5] - 2.5)
        self.play(FadeOut(header), FadeOut(set_a), FadeOut(set_b), FadeOut(la), FadeOut(lb), FadeOut(arrows), FadeOut(match))

        # --- Segment 6: Same cardinality ---
        header = Text("Same Cardinality!", font_size=40, color=GREEN).to_edge(UP, buff=0.5)
        eq = MathTex(r"|A| = |B| = 3", font_size=48, color=GREEN)
        desc = Text("A perfect pairing means same size", font_size=30, color=WHITE)
        desc.next_to(eq, DOWN, buff=0.5)
        self.play(Write(header), Write(eq))
        self.play(FadeIn(desc))
        self.wait(d[6] - 2.5)
        self.play(FadeOut(header), FadeOut(eq), FadeOut(desc))

        # --- Segment 7: Different sizes ---
        header = Text("Different Cardinality", font_size=38, color=RED).to_edge(UP, buff=0.5)
        sa = MathTex(r"A = \{1, 2, 3\}", font_size=38, color=YELLOW).move_to(UP * 0.5)
        sb = MathTex(r"B = \{x, y\}", font_size=38, color=RED).next_to(sa, DOWN, buff=0.5)
        neq = MathTex(r"|A| = 3 \neq 2 = |B|", font_size=38, color=RED).next_to(sb, DOWN, buff=0.5)
        self.play(Write(header), Write(sa))
        self.play(Write(sb))
        self.play(Write(neq))
        self.wait(d[7] - 3)
        self.play(FadeOut(header), FadeOut(sa), FadeOut(sb), FadeOut(neq))

        # --- Segment 8: Aleph naught ---
        header = Text("Infinite Cardinality", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        aleph = MathTex(r"|\mathbb{N}| = \aleph_0", font_size=52, color=YELLOW)
        desc = Text("Aleph-naught: the cardinality\nof the natural numbers", font_size=30, color=WHITE)
        desc.next_to(aleph, DOWN, buff=0.5)
        self.play(Write(header), Write(aleph))
        self.play(FadeIn(desc))
        self.wait(d[8] - 3)
        self.play(FadeOut(header), FadeOut(aleph), FadeOut(desc))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("Cardinality measures set size\nusing one-to-one pairings", font_size=36, color=GOLD)
        sub = Text("Even infinite sets have a well-defined size", font_size=28, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
