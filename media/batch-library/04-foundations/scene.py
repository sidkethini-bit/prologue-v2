from manim import *

class MathInductionDominoScene(Scene):
    D = [7.58, 8.83, 11.11, 10.51, 10.12, 9.28, 9.36, 10.46, 11.49, 9.62]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Mathematical Induction", font_size=44, color=BLUE)
        subtitle = Text("The Domino Effect of Proof", font_size=30, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: What is induction ---
        header = Text("What Is Induction?", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        line1 = Text("A method to prove statements", font_size=32, color=WHITE)
        line2 = Text("for ALL natural numbers", font_size=32, color=YELLOW)
        line2.next_to(line1, DOWN, buff=0.4)
        desc = VGroup(line1, line2)
        self.play(Write(header))
        self.play(FadeIn(desc))
        self.wait(d[1] - 2.5)
        self.play(FadeOut(header), FadeOut(desc))

        # --- Segment 2: Row of dominoes ---
        header = Text("Imagine a Row of Dominoes", font_size=36, color=BLUE).to_edge(UP, buff=0.5)
        dominoes = VGroup()
        for i in range(8):
            domino = Rectangle(width=0.4, height=1.2, color=WHITE, fill_opacity=0.8, fill_color=BLUE_D)
            domino.move_to(LEFT * 3.5 + RIGHT * i * 1.0)
            lbl = Text(str(i + 1), font_size=20, color=WHITE).move_to(domino)
            dominoes.add(VGroup(domino, lbl))
        self.play(Write(header))
        self.play(LaggedStart(*[FadeIn(dom, shift=UP * 0.3) for dom in dominoes], lag_ratio=0.1))
        self.wait(d[2] - 3)
        self.play(FadeOut(header), FadeOut(dominoes))

        # --- Segment 3: Base case ---
        header = Text("Step 1: Base Case", font_size=40, color=GREEN).to_edge(UP, buff=0.5)
        domino1 = Rectangle(width=0.6, height=1.5, color=WHITE, fill_opacity=0.8, fill_color=GREEN)
        domino1.move_to(LEFT * 1)
        lbl1 = MathTex("n=1", font_size=36, color=WHITE).move_to(domino1)
        push = Text("Push!", font_size=36, color=YELLOW).next_to(domino1, LEFT, buff=0.8)
        desc = Text("Prove true for the first case", font_size=30, color=WHITE).to_edge(DOWN, buff=0.5)
        self.play(Write(header), FadeIn(domino1), FadeIn(lbl1))
        self.play(Write(push), FadeIn(desc))
        self.wait(d[3] - 3)
        self.play(FadeOut(header), FadeOut(domino1), FadeOut(lbl1), FadeOut(push), FadeOut(desc))

        # --- Segment 4: First domino tips ---
        header = Text("The First Domino Falls!", font_size=40, color=GREEN).to_edge(UP, buff=0.5)
        dom_up = Rectangle(width=0.6, height=1.5, color=GREEN, fill_opacity=0.8).move_to(LEFT * 1)
        check = Text("Base case verified", font_size=36, color=GREEN)
        check.next_to(dom_up, RIGHT, buff=1.0)
        self.play(Write(header), FadeIn(dom_up))
        self.play(Rotate(dom_up, angle=-PI / 3, about_point=dom_up.get_bottom()))
        self.play(Write(check))
        self.wait(d[4] - 3)
        self.play(FadeOut(header), FadeOut(dom_up), FadeOut(check))

        # --- Segment 5: Inductive step concept ---
        header = Text("Step 2: Inductive Step", font_size=40, color=YELLOW).to_edge(UP, buff=0.5)
        line1 = Text("Assume it works for some k", font_size=34, color=WHITE)
        line2 = Text("Then prove it works for k + 1", font_size=34, color=YELLOW)
        line2.next_to(line1, DOWN, buff=0.5)
        self.play(Write(header))
        self.play(FadeIn(line1))
        self.play(FadeIn(line2))
        self.wait(d[5] - 3)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2))

        # --- Segment 6: If k falls then k+1 falls ---
        header = Text("If Domino k Falls...", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        dk = Rectangle(width=0.6, height=1.3, color=YELLOW, fill_opacity=0.8).move_to(LEFT * 1.5)
        dk1 = Rectangle(width=0.6, height=1.3, color=GREY, fill_opacity=0.5).move_to(RIGHT * 0.5)
        lk = MathTex("k", font_size=36, color=WHITE).move_to(dk)
        lk1 = MathTex("k+1", font_size=30, color=WHITE).move_to(dk1)
        arrow = Arrow(dk.get_right(), dk1.get_left(), color=YELLOW, buff=0.1)
        result = Text("...then k+1 must fall too!", font_size=34, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(Write(header), FadeIn(dk), FadeIn(lk), FadeIn(dk1), FadeIn(lk1))
        self.play(GrowArrow(arrow))
        self.play(Write(result), dk1.animate.set_fill(GREEN, 0.8))
        self.wait(d[6] - 3.5)
        self.play(FadeOut(header), FadeOut(dk), FadeOut(dk1), FadeOut(lk), FadeOut(lk1), FadeOut(arrow), FadeOut(result))

        # --- Segment 7: All dominoes fall ---
        header = Text("All Dominoes Fall!", font_size=40, color=GREEN).to_edge(UP, buff=0.5)
        doms = VGroup()
        for i in range(8):
            r = Rectangle(width=0.4, height=1.0, color=WHITE, fill_opacity=0.8, fill_color=GREEN_D)
            r.move_to(LEFT * 3.5 + RIGHT * i * 1.0)
            doms.add(r)
        self.play(Write(header), FadeIn(doms))
        for dom in doms:
            self.play(Rotate(dom, angle=-PI / 3, about_point=dom.get_bottom()), run_time=0.3)
        self.wait(d[7] - 4.5)
        self.play(FadeOut(header), FadeOut(doms))

        # --- Segment 8: Formula example ---
        header = Text("Classic Example", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        formula = MathTex(r"1 + 2 + 3 + \cdots + n = \frac{n(n+1)}{2}", font_size=42)
        base = MathTex(r"n=1:\quad 1 = \frac{1 \cdot 2}{2} \;\checkmark", font_size=34, color=GREEN)
        base.next_to(formula, DOWN, buff=0.6)
        self.play(Write(header), Write(formula))
        self.play(FadeIn(base))
        self.wait(d[8] - 3)
        self.play(FadeOut(header), FadeOut(formula), FadeOut(base))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("Induction proves a statement\nfor ALL natural numbers", font_size=38, color=GOLD)
        sub = Text("Base case + Inductive step = Complete proof", font_size=28, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
