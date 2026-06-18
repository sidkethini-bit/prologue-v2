from manim import *

class SubsetsScene(Scene):
    D = [9.21, 9.57, 7.24, 8.71, 10.34, 11.16, 7.17, 8.73, 9.33, 7.75]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Subsets", font_size=44, color=BLUE)
        subtitle = Text("Sets Within Sets", font_size=30, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Set A ---
        header = Text("Set A", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        sa = MathTex(r"A = \{1, 2, 3, 4, 5\}", font_size=48, color=WHITE)
        self.play(Write(header), Write(sa))
        self.wait(d[1] - 2)
        self.play(FadeOut(header), FadeOut(sa))

        # --- Segment 2: Set B ---
        header = Text("Set B", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        sb = MathTex(r"B = \{2, 4\}", font_size=48, color=YELLOW)
        desc = Text("A smaller collection of elements", font_size=28, color=WHITE)
        desc.next_to(sb, DOWN, buff=0.5)
        self.play(Write(header), Write(sb))
        self.play(FadeIn(desc))
        self.wait(d[2] - 2.5)
        self.play(FadeOut(header), FadeOut(sb), FadeOut(desc))

        # --- Segment 3: Draw circle A with B inside ---
        header = Text("Visualizing Subsets", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        big = Circle(radius=2.2, color=BLUE, stroke_width=3).move_to(DOWN * 0.3)
        small = Circle(radius=1.0, color=YELLOW, stroke_width=3).move_to(DOWN * 0.3 + LEFT * 0.3)
        la = Text("A", font_size=30, color=BLUE).next_to(big, UR, buff=-0.3)
        lb = Text("B", font_size=30, color=YELLOW).move_to(small.get_center() + UP * 0.5)
        elems_a = VGroup(
            MathTex("1", font_size=28, color=WHITE).move_to(big.get_center() + RIGHT * 1.5 + UP * 0.5),
            MathTex("3", font_size=28, color=WHITE).move_to(big.get_center() + RIGHT * 1.3 + DOWN * 0.5),
            MathTex("5", font_size=28, color=WHITE).move_to(big.get_center() + RIGHT * 0.5 + DOWN * 1.2),
        )
        elems_b = VGroup(
            MathTex("2", font_size=28, color=YELLOW).move_to(small.get_center() + LEFT * 0.2 + DOWN * 0.2),
            MathTex("4", font_size=28, color=YELLOW).move_to(small.get_center() + RIGHT * 0.3 + UP * 0.1),
        )
        self.play(Write(header), Create(big), FadeIn(la))
        self.play(Create(small), FadeIn(lb))
        self.play(FadeIn(elems_a), FadeIn(elems_b))
        self.wait(d[3] - 3.5)

        # --- Segment 4: Test 2 ∈ B? ---
        test1 = MathTex(r"2 \in B\;?", font_size=40, color=YELLOW).to_edge(DOWN, buff=0.5)
        ans1 = Text("YES!", font_size=36, color=GREEN).next_to(test1, RIGHT, buff=0.5)
        self.play(Write(test1))
        self.play(elems_b[0].animate.set_color(GREEN), Write(ans1))
        self.wait(d[4] - 2.5)
        self.play(FadeOut(test1), FadeOut(ans1), elems_b[0].animate.set_color(YELLOW))

        # --- Segment 5: Test 3 ∈ B? ---
        test2 = MathTex(r"3 \in B\;?", font_size=40, color=WHITE).to_edge(DOWN, buff=0.5)
        ans2 = Text("NO!", font_size=36, color=RED).next_to(test2, RIGHT, buff=0.5)
        self.play(Write(test2))
        self.play(Write(ans2))
        self.wait(d[5] - 2)
        self.play(FadeOut(test2), FadeOut(ans2))
        self.play(FadeOut(header), FadeOut(big), FadeOut(small), FadeOut(la), FadeOut(lb), FadeOut(elems_a), FadeOut(elems_b))

        # --- Segment 6: B ⊆ A notation ---
        header = Text("Subset Notation", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        notation = MathTex(r"B \subseteq A", font_size=52, color=YELLOW)
        desc = Text("Every element of B is also in A", font_size=30, color=WHITE)
        desc.next_to(notation, DOWN, buff=0.5)
        self.play(Write(header), Write(notation))
        self.play(FadeIn(desc))
        self.wait(d[6] - 2.5)
        self.play(FadeOut(header), FadeOut(notation), FadeOut(desc))

        # --- Segment 7: Every element test ---
        header = Text("Checking Every Element", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        c1 = MathTex(r"2 \in A\;? \quad \checkmark", font_size=36, color=GREEN)
        c2 = MathTex(r"4 \in A\;? \quad \checkmark", font_size=36, color=GREEN)
        c2.next_to(c1, DOWN, buff=0.4)
        result = Text("All elements of B are in A", font_size=30, color=GREEN)
        result.next_to(c2, DOWN, buff=0.5)
        self.play(Write(header))
        self.play(Write(c1))
        self.play(Write(c2))
        self.play(FadeIn(result))
        self.wait(d[7] - 3.5)
        self.play(FadeOut(header), FadeOut(c1), FadeOut(c2), FadeOut(result))

        # --- Segment 8: Proper subset ---
        header = Text("Proper Subset", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        notation = MathTex(r"B \subset A", font_size=48, color=YELLOW)
        desc = Text("B is inside A, but B is NOT equal to A", font_size=30, color=WHITE)
        desc.next_to(notation, DOWN, buff=0.5)
        desc2 = Text("A has elements that B does not", font_size=28, color=YELLOW)
        desc2.next_to(desc, DOWN, buff=0.4)
        self.play(Write(header), Write(notation))
        self.play(FadeIn(desc))
        self.play(FadeIn(desc2))
        self.wait(d[8] - 3)
        self.play(FadeOut(header), FadeOut(notation), FadeOut(desc), FadeOut(desc2))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("A subset contains only elements\nthat belong to the larger set", font_size=36, color=GOLD)
        sub = MathTex(r"B \subseteq A \iff \forall x \in B,\; x \in A", font_size=32, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
