from manim import *


class PermutationsCombinationsScene(Scene):
    D = [4.88, 4.8, 4.42, 4.58, 4.72, 5.92, 5.25, 5.92, 5.62, 6.6]

    def construct(self):
        d = self.D
        t0 = Text("Permutations vs Combinations", font_size=38, color=BLUE)
        self.play(Write(t0), run_time=1.6)
        self.wait(d[0] - 1.6)

        p_txt = Text("Permutation: order matters", font_size=30, color=YELLOW).shift(UP * 1.2)
        c_txt = Text("Combination: order ignored", font_size=30, color=TEAL).shift(DOWN * 1.2)
        self.play(ReplacementTransform(t0, p_txt), run_time=0.9)
        self.play(FadeIn(c_txt, shift=RIGHT), run_time=0.9)
        self.wait(d[1] - 0.9 - 0.9)

        self.play(FadeOut(p_txt), FadeOut(c_txt), run_time=0.4)
        r = Dot(radius=0.22, color=RED).shift(LEFT * 1.6)
        g = Dot(radius=0.22, color=GREEN).shift(ORIGIN)
        b = Dot(radius=0.22, color=BLUE).shift(RIGHT * 1.6)
        cap = Text("three distinct balls", font_size=28).to_edge(UP)
        self.play(Write(cap), GrowFromCenter(r), GrowFromCenter(g), GrowFromCenter(b), run_time=1.5)
        self.wait(d[2] - 1.5)

        p0, p1, p2 = LEFT * 1.5 + DOWN * 0.2, DOWN * 0.2, RIGHT * 1.5 + DOWN * 0.2
        self.play(
            r.animate.move_to(p0),
            g.animate.move_to(p1),
            b.animate.move_to(p2),
            run_time=1.2,
        )
        perm_lbl = Text("one ordered lineup", font_size=26, color=YELLOW).next_to(g, DOWN, buff=0.55)
        self.play(Write(perm_lbl), run_time=0.8)
        self.wait(d[3] - 1.2 - 0.8)

        self.play(
            r.animate.move_to(p2),
            b.animate.move_to(p0),
            run_time=1.3,
        )
        self.play(Indicate(perm_lbl, color=YELLOW), run_time=0.6)
        self.wait(d[4] - 1.3 - 0.6)

        self.play(FadeOut(perm_lbl), FadeOut(cap), run_time=0.35)
        pair1 = VGroup(Dot(radius=0.2, color=RED), Dot(radius=0.2, color=GREEN)).arrange(RIGHT, buff=0.4)
        pair2 = VGroup(Dot(radius=0.2, color=GREEN), Dot(radius=0.2, color=RED)).arrange(RIGHT, buff=0.4)
        pair2.next_to(pair1, DOWN, buff=0.45)
        combo_note = Text("same pair of colors", font_size=26, color=TEAL).to_edge(UP)
        self.play(FadeOut(r), FadeOut(g), FadeOut(b), run_time=0.35)
        self.play(Write(combo_note), FadeIn(pair1, shift=UP), run_time=1.2)
        self.play(FadeIn(pair2, shift=UP), run_time=1.0)
        self.wait(d[5] - 0.35 - 0.35 - 1.2 - 1.0)

        eq = Text("counts once as a combination", font_size=26).next_to(pair2, DOWN, buff=0.4)
        self.play(Write(eq), run_time=1.2)
        self.wait(d[6] - 1.2)

        self.play(FadeOut(eq), FadeOut(pair1), FadeOut(pair2), FadeOut(combo_note), run_time=0.45)
        summary = VGroup(
            Text("Permutations: factorial growth", font_size=26, color=YELLOW),
            Text("Combinations: choose without order", font_size=26, color=TEAL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(ORIGIN)
        self.play(Write(summary[0]), run_time=1.2)
        self.play(Write(summary[1]), run_time=1.2)
        self.wait(d[7] - 1.2 - 1.2)

        fac = Text("n!   vs   n choose k", font_size=36, color=WHITE)
        self.play(ReplacementTransform(summary, fac), run_time=1.5)
        self.wait(d[8] - 1.5)

        end_txt = Text("Arrange all vs choose a subset", font_size=30, color=WHITE).to_edge(DOWN)
        self.play(Write(end_txt), Indicate(fac, color=BLUE), run_time=1.5)
        self.wait(max(0.1, d[9] - 1.5 - 0.5 - 0.5))
        self.play(FadeOut(VGroup(fac, end_txt)), run_time=0.5)
        self.wait(0.5)
