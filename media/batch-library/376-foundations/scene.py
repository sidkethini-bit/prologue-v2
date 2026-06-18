from manim import *

class AxiomTheoremTreeScene(Scene):
    D = [8.13, 8.08, 10.22, 9.02, 9.62, 11.37, 6.74, 8.42, 7.05, 9.86]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Axioms to Theorems", font_size=44, color=BLUE)
        subtitle = Text("How Mathematics Builds Knowledge", font_size=28, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Axioms are starting truths ---
        header = Text("What Are Axioms?", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        line1 = Text("Axioms are statements accepted", font_size=32, color=WHITE)
        line2 = Text("as true WITHOUT proof", font_size=32, color=YELLOW)
        line2.next_to(line1, DOWN, buff=0.4)
        self.play(Write(header))
        self.play(FadeIn(line1), FadeIn(line2))
        self.wait(d[1] - 2.5)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2))

        # --- Segment 2: Three axiom boxes ---
        header = Text("Starting Points", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        axioms = VGroup()
        for i, txt in enumerate(["Axiom 1", "Axiom 2", "Axiom 3"]):
            box = RoundedRectangle(width=2.5, height=0.8, color=YELLOW, fill_opacity=0.3, corner_radius=0.15)
            box.move_to(LEFT * 3.5 + RIGHT * i * 3.5 + UP * 1.5)
            lbl = Text(txt, font_size=26, color=YELLOW).move_to(box)
            axioms.add(VGroup(box, lbl))
        self.play(Write(header))
        self.play(LaggedStart(*[FadeIn(a) for a in axioms], lag_ratio=0.2))
        self.wait(d[2] - 2.5)

        # --- Segment 3: Arrows to lemmas ---
        lemmas = VGroup()
        lemma_arrows = VGroup()
        for i, txt in enumerate(["Lemma A", "Lemma B"]):
            box = RoundedRectangle(width=2.2, height=0.8, color=GREEN, fill_opacity=0.3, corner_radius=0.15)
            box.move_to(LEFT * 2 + RIGHT * i * 4)
            lbl = Text(txt, font_size=26, color=GREEN).move_to(box)
            lemmas.add(VGroup(box, lbl))
        for i in range(2):
            arr = Arrow(axioms[i][0].get_bottom(), lemmas[i][0].get_top(), color=WHITE, buff=0.1, stroke_width=2)
            lemma_arrows.add(arr)
        arr3 = Arrow(axioms[2][0].get_bottom(), lemmas[1][0].get_top(), color=WHITE, buff=0.1, stroke_width=2)
        lemma_arrows.add(arr3)
        self.play(LaggedStart(*[GrowArrow(a) for a in lemma_arrows], lag_ratio=0.2))
        self.play(LaggedStart(*[FadeIn(l) for l in lemmas], lag_ratio=0.2))
        self.wait(d[3] - 2.5)

        # --- Segment 4: Arrows to theorems ---
        thm_box = RoundedRectangle(width=2.8, height=0.8, color=BLUE, fill_opacity=0.3, corner_radius=0.15)
        thm_box.move_to(DOWN * 2)
        thm_lbl = Text("Theorem", font_size=28, color=BLUE).move_to(thm_box)
        thm = VGroup(thm_box, thm_lbl)
        thm_arrows = VGroup()
        for l in lemmas:
            arr = Arrow(l[0].get_bottom(), thm_box.get_top(), color=WHITE, buff=0.1, stroke_width=2)
            thm_arrows.add(arr)
        self.play(LaggedStart(*[GrowArrow(a) for a in thm_arrows], lag_ratio=0.2))
        self.play(FadeIn(thm))
        self.wait(d[4] - 2)
        self.play(FadeOut(header), FadeOut(axioms), FadeOut(lemma_arrows), FadeOut(lemmas), FadeOut(thm_arrows), FadeOut(thm))

        # --- Segment 5: Full tree overview ---
        header = Text("The Tree of Knowledge", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        tree_desc = Text("Axioms at the top\nLemmas in the middle\nTheorems at the bottom", font_size=30, color=WHITE)
        self.play(Write(header), FadeIn(tree_desc))
        self.wait(d[5] - 2)
        self.play(FadeOut(header), FadeOut(tree_desc))

        # --- Segment 6: Highlight one path ---
        header = Text("Following One Path", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        a_box = RoundedRectangle(width=2.2, height=0.7, color=YELLOW, fill_opacity=0.4, corner_radius=0.15).move_to(UP * 2)
        a_lbl = Text("Axiom", font_size=26, color=YELLOW).move_to(a_box)
        l_box = RoundedRectangle(width=2.2, height=0.7, color=GREEN, fill_opacity=0.4, corner_radius=0.15)
        l_lbl = Text("Lemma", font_size=26, color=GREEN).move_to(l_box)
        t_box = RoundedRectangle(width=2.2, height=0.7, color=BLUE, fill_opacity=0.4, corner_radius=0.15).move_to(DOWN * 2)
        t_lbl = Text("Theorem", font_size=26, color=BLUE).move_to(t_box)
        a1 = Arrow(a_box.get_bottom(), l_box.get_top(), color=YELLOW, buff=0.1)
        a2 = Arrow(l_box.get_bottom(), t_box.get_top(), color=GREEN, buff=0.1)
        self.play(Write(header))
        self.play(FadeIn(a_box), FadeIn(a_lbl))
        self.play(GrowArrow(a1), FadeIn(l_box), FadeIn(l_lbl))
        self.play(GrowArrow(a2), FadeIn(t_box), FadeIn(t_lbl))
        self.wait(d[6] - 3.5)
        self.play(FadeOut(header), FadeOut(a_box), FadeOut(a_lbl), FadeOut(l_box), FadeOut(l_lbl), FadeOut(t_box), FadeOut(t_lbl), FadeOut(a1), FadeOut(a2))

        # --- Segment 7: Each level proven from above ---
        header = Text("Building on What We Know", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        line1 = Text("Each new result is PROVEN", font_size=32, color=WHITE)
        line2 = Text("from results that came before", font_size=32, color=YELLOW)
        line2.next_to(line1, DOWN, buff=0.4)
        self.play(Write(header))
        self.play(FadeIn(line1), FadeIn(line2))
        self.wait(d[7] - 2.5)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2))

        # --- Segment 8: Growing knowledge ---
        header = Text("Expanding Knowledge", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        desc = Text("From a few axioms, we derive\nhundreds of theorems", font_size=32, color=WHITE)
        desc2 = Text("Each one rests on solid foundations", font_size=28, color=GREEN)
        desc2.next_to(desc, DOWN, buff=0.5)
        self.play(Write(header))
        self.play(FadeIn(desc))
        self.play(FadeIn(desc2))
        self.wait(d[8] - 3)
        self.play(FadeOut(header), FadeOut(desc), FadeOut(desc2))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("Math builds from axioms\nthrough lemmas to theorems", font_size=36, color=GOLD)
        sub = Text("Every result is proven from what came before", font_size=28, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
