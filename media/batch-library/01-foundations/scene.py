from manim import *

class SetsVennDiagramScene(Scene):
    D = [9.48, 12.07, 10.63, 7.6, 8.18, 6.88, 9.02, 10.17, 7.6, 10.08]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Sets & Venn Diagrams", font_size=44, color=BLUE)
        subtitle = Text("Union, Intersection, Complement", font_size=28, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Set A and Set B ---
        header = Text("Two Sets", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        sa = MathTex(r"A = \{1, 2, 3, 4\}", font_size=40, color=YELLOW).move_to(LEFT * 2.5 + UP * 0.3)
        sb = MathTex(r"B = \{3, 4, 5, 6\}", font_size=40, color=GREEN).move_to(RIGHT * 2.5 + UP * 0.3)
        desc = Text("They share some elements", font_size=28, color=WHITE).to_edge(DOWN, buff=0.5)
        self.play(Write(header), Write(sa), Write(sb))
        self.play(FadeIn(desc))
        self.wait(d[1] - 2.5)
        self.play(FadeOut(header), FadeOut(sa), FadeOut(sb), FadeOut(desc))

        # --- Segment 2: Draw circles with elements ---
        header = Text("Venn Diagram", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        ca = Circle(radius=1.8, color=YELLOW, stroke_width=3).move_to(LEFT * 1.2 + DOWN * 0.3)
        cb = Circle(radius=1.8, color=GREEN, stroke_width=3).move_to(RIGHT * 1.2 + DOWN * 0.3)
        la = Text("A", font_size=28, color=YELLOW).next_to(ca, UL, buff=-0.2)
        lb = Text("B", font_size=28, color=GREEN).next_to(cb, UR, buff=-0.2)
        e1 = MathTex("1", font_size=28, color=WHITE).move_to(LEFT * 2.5 + DOWN * 0.1)
        e2 = MathTex("2", font_size=28, color=WHITE).move_to(LEFT * 2.3 + DOWN * 0.8)
        e3 = MathTex("3", font_size=28, color=WHITE).move_to(DOWN * 0.1)
        e4 = MathTex("4", font_size=28, color=WHITE).move_to(DOWN * 0.7)
        e5 = MathTex("5", font_size=28, color=WHITE).move_to(RIGHT * 2.3 + DOWN * 0.1)
        e6 = MathTex("6", font_size=28, color=WHITE).move_to(RIGHT * 2.5 + DOWN * 0.8)
        elems = VGroup(e1, e2, e3, e4, e5, e6)
        self.play(Write(header), Create(ca), Create(cb), FadeIn(la), FadeIn(lb))
        self.play(FadeIn(elems))
        self.wait(d[2] - 3)

        # --- Segment 3: Intersection ---
        int_header = Text("Intersection", font_size=38, color=YELLOW).to_edge(UP, buff=0.5)
        int_region = Intersection(ca, cb, color=YELLOW, fill_opacity=0.3)
        int_label = MathTex(r"A \cap B = \{3, 4\}", font_size=34, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(Transform(header, int_header))
        self.play(FadeIn(int_region), Write(int_label))
        self.wait(d[3] - 2.5)
        self.play(FadeOut(int_region), FadeOut(int_label))

        # --- Segment 4: Union ---
        union_header = Text("Union", font_size=38, color=GREEN).to_edge(UP, buff=0.5)
        union_region = Union(ca, cb, color=GREEN, fill_opacity=0.2)
        union_label = MathTex(r"A \cup B = \{1,2,3,4,5,6\}", font_size=34, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(Transform(header, union_header))
        self.play(FadeIn(union_region), Write(union_label))
        self.wait(d[4] - 2.5)
        self.play(FadeOut(union_region), FadeOut(union_label))

        # --- Segment 5: Complement ---
        comp_header = Text("Complement", font_size=38, color=RED).to_edge(UP, buff=0.5)
        rect = Rectangle(width=8, height=4.5, color=WHITE, stroke_width=1).move_to(DOWN * 0.3)
        u_lbl = Text("U", font_size=24, color=WHITE).move_to(rect.get_corner(UL) + DR * 0.3)
        comp_desc = Text("Everything outside A", font_size=28, color=RED)
        comp_label = MathTex(r"A' = U \setminus A", font_size=34, color=RED)
        VGroup(comp_desc, comp_label).arrange(DOWN, buff=0.3).to_edge(DOWN, buff=0.3)
        self.play(Transform(header, comp_header), FadeIn(rect), FadeIn(u_lbl))
        self.play(ca.animate.set_fill(BLUE, 0.3))
        self.play(Write(comp_desc), Write(comp_label))
        self.wait(d[5] - 3)
        self.play(ca.animate.set_fill(BLUE, 0), FadeOut(comp_desc), FadeOut(comp_label), FadeOut(rect), FadeOut(u_lbl))
        self.play(FadeOut(header), FadeOut(ca), FadeOut(cb), FadeOut(la), FadeOut(lb), FadeOut(elems))

        # --- Segment 6: Three operations summary ---
        header = Text("Three Key Operations", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        ops = VGroup(
            MathTex(r"A \cap B", font_size=40, color=YELLOW),
            Text("=  elements in BOTH", font_size=28, color=WHITE),
        ).arrange(RIGHT, buff=0.3).move_to(UP * 0.8)
        ops2 = VGroup(
            MathTex(r"A \cup B", font_size=40, color=GREEN),
            Text("=  elements in EITHER", font_size=28, color=WHITE),
        ).arrange(RIGHT, buff=0.3)
        ops3 = VGroup(
            MathTex(r"A'", font_size=40, color=RED),
            Text("=  elements NOT in A", font_size=28, color=WHITE),
        ).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.8)
        self.play(Write(header))
        self.play(FadeIn(ops), FadeIn(ops2), FadeIn(ops3))
        self.wait(d[6] - 2.5)
        self.play(FadeOut(header), FadeOut(ops), FadeOut(ops2), FadeOut(ops3))

        # --- Segment 7: Venn diagrams are visual tools ---
        header = Text("Why Venn Diagrams?", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        line1 = Text("They make set relationships visual", font_size=32, color=WHITE)
        line2 = Text("Overlapping regions show shared elements", font_size=30, color=YELLOW)
        line2.next_to(line1, DOWN, buff=0.5)
        self.play(Write(header))
        self.play(FadeIn(line1), FadeIn(line2))
        self.wait(d[7] - 2.5)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2))

        # --- Segment 8: Real world analogy ---
        header = Text("Real World", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        line1 = Text("A = students who play soccer", font_size=28, color=YELLOW)
        line2 = Text("B = students who play basketball", font_size=28, color=GREEN)
        line3 = Text("A intersection B = students who play BOTH", font_size=28, color=WHITE)
        VGroup(line1, line2, line3).arrange(DOWN, buff=0.4)
        self.play(Write(header))
        self.play(FadeIn(line1), FadeIn(line2), FadeIn(line3))
        self.wait(d[8] - 2.5)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2), FadeOut(line3))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("Union combines, Intersection overlaps,\nComplement excludes", font_size=36, color=GOLD)
        sub = Text("Venn diagrams visualize these operations", font_size=28, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
