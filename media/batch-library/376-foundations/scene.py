from manim import *


class AxiomTheoremTreeScene(Scene):
    D = [5.45, 4.7, 4.78, 5.0, 4.4, 4.92, 4.78, 5.23, 4.7, 4.92]

    def construct(self):
        d = self.D
        ax = Text("Axioms", font_size=34, color=YELLOW)
        ax.to_edge(DOWN).shift(LEFT * 3)
        self.play(Write(ax), run_time=0.85)
        self.wait(d[0] - 0.85)

        self.play(ax.animate.shift(RIGHT * 0.2), run_time=0.25)
        lem = Text("Lemmas", font_size=32, color=GRAY_B).move_to(LEFT * 2 + DOWN * 0.8)
        self.play(FadeIn(lem), run_time=0.55)
        self.wait(d[1] - 0.55 - 0.25)

        self.play(FadeOut(lem), run_time=0.2)
        sup = Text("Lemmas + axioms support theorems", font_size=28).move_to(UP * 0.2)
        self.play(Write(sup), run_time=0.75)
        self.wait(d[2] - 0.75 - 0.2)

        self.play(FadeOut(sup), run_time=0.2)
        th = Text("Theorem: proved statement", font_size=32, color=GREEN).shift(UP * 1.2)
        self.play(Write(th), run_time=0.75)
        self.wait(d[3] - 0.75 - 0.2)

        self.play(FadeOut(th), run_time=0.2)
        root = Rectangle(width=1.4, height=0.55, color=YELLOW, fill_opacity=0.25)
        root.move_to(DOWN * 2 + LEFT * 3)
        rtxt = Text("Ax", font_size=22).move_to(root.get_center())
        self.play(Create(root), FadeIn(rtxt), run_time=0.55)
        self.wait(d[4] - 0.55 - 0.2)

        l1 = Rectangle(width=1.2, height=0.5, color=GRAY_B, fill_opacity=0.2)
        l2 = Rectangle(width=1.2, height=0.5, color=GRAY_B, fill_opacity=0.2)
        l1.move_to(LEFT * 1.5 + DOWN * 0.8)
        l2.move_to(LEFT * 0.2 + DOWN * 0.8)
        a1 = Arrow(root.get_top(), l1.get_bottom(), buff=0.05, color=WHITE)
        a2 = Arrow(root.get_top(), l2.get_bottom(), buff=0.05, color=WHITE)
        t1 = Text("L1", font_size=20).move_to(l1.get_center())
        t2 = Text("L2", font_size=20).move_to(l2.get_center())
        self.play(Create(l1), Create(l2), Create(a1), Create(a2), FadeIn(t1), FadeIn(t2), run_time=0.75)
        self.wait(d[5] - 0.75 - 0.2)

        tbox = Rectangle(width=1.5, height=0.55, color=GREEN, fill_opacity=0.2)
        tbox.move_to(UP * 0.5 + RIGHT * 0.3)
        ttx = Text("Thm", font_size=22).move_to(tbox.get_center())
        aa1 = Arrow(l1.get_top(), tbox.get_bottom(), buff=0.05)
        aa2 = Arrow(l2.get_top(), tbox.get_bottom(), buff=0.05)
        self.play(Create(tbox), Create(aa1), Create(aa2), FadeIn(ttx), run_time=0.75)
        self.wait(d[6] - 0.75 - 0.2)

        tbox2 = Rectangle(width=1.5, height=0.55, color=BLUE, fill_opacity=0.2)
        tbox2.move_to(UP * 1.8 + RIGHT * 1.2)
        ttx2 = Text("Thm'", font_size=22).move_to(tbox2.get_center())
        a3 = Arrow(tbox.get_top(), tbox2.get_bottom(), buff=0.05)
        self.play(Create(tbox2), Create(a3), FadeIn(ttx2), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.2)

        self.play(FadeOut(ax), run_time=0.2)
        org = Text("Knowledge organized by dependency", font_size=28).to_edge(DOWN)
        self.play(Write(org), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.2)

        self.play(FadeOut(org), run_time=0.2)
        trace = Text("Every theorem traces back to axioms", font_size=30, color=BLUE)
        trace.to_edge(DOWN)
        self.play(Write(trace), run_time=0.75)
        self.wait(d[9] - 0.75 - 0.2)

        self.play(
            FadeOut(trace), FadeOut(tbox2), FadeOut(ttx2), FadeOut(a3),
            FadeOut(tbox), FadeOut(ttx), FadeOut(aa1), FadeOut(aa2),
            FadeOut(l1), FadeOut(l2), FadeOut(t1), FadeOut(t2), FadeOut(a1), FadeOut(a2),
            FadeOut(root), FadeOut(rtxt), run_time=0.45,
        )
        self.wait(0.5)
