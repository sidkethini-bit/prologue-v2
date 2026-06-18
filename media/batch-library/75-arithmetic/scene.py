from manim import *


class DistributiveAreaScene(Scene):
    D = [6.42, 5.83, 7.48, 6.12, 5.45, 5.83, 6.05, 5.53, 5.6, 5.98]

    def construct(self):
        d = self.D
        title = Text("Distributive property (area)", font_size=40, color=BLUE)
        self.play(Write(title), run_time=1.5)
        self.wait(d[0] - 1.5)

        self.play(FadeOut(title), run_time=0.5)
        k, a_len, b_len = 2.0, 2.0, 3.0
        h = 2.2
        left = Rectangle(width=a_len, height=h, color=YELLOW, fill_opacity=0.4, stroke_width=3)
        right = Rectangle(width=b_len, height=h, color=GREEN, fill_opacity=0.35, stroke_width=3)
        right.next_to(left, RIGHT, buff=0)
        whole = VGroup(left, right)
        whole.move_to(ORIGIN)
        split = DashedLine(left.get_corner(UR), left.get_corner(DR), color=WHITE)
        self.play(Create(left), Create(right), Create(split), run_time=1.5)
        self.wait(d[1] - 2.0)

        wlab = MathTex(r"a+b", font_size=36).next_to(whole, DOWN, buff=0.25)
        hlab = MathTex(r"k", font_size=36).next_to(whole, LEFT, buff=0.25)
        self.play(Write(wlab), Write(hlab), run_time=1.0)
        self.wait(d[2] - 1.5)

        al = MathTex(r"ka", font_size=34, color=YELLOW).move_to(left.get_center())
        br = MathTex(r"kb", font_size=34, color=GREEN).move_to(right.get_center())
        self.play(FadeIn(al), FadeIn(br), run_time=0.75)
        self.wait(d[3] - 1.25)

        self.play(Indicate(VGroup(left, right), scale_factor=1.03), run_time=1.0)
        self.wait(d[4] - 1.5)

        formula = MathTex(r"k(a+b)", r"=", r"ka", r"+", r"kb", font_size=44)
        formula.arrange(RIGHT, buff=0.25).to_edge(DOWN, buff=0.55)
        self.play(Write(formula), run_time=1.5)
        self.wait(d[5] - 2.0)

        box = SurroundingRectangle(formula, color=BLUE, buff=0.12)
        self.play(Create(box), run_time=0.75)
        self.wait(d[6] - 1.75)

        self.play(FadeOut(box), run_time=0.5)
        note = Text("Numbers or variables — same picture", font_size=30, color=GRAY)
        note.next_to(formula, UP, buff=0.35)
        self.play(FadeIn(note), run_time=0.75)
        self.wait(d[7] - 1.25)

        self.play(FadeOut(note), run_time=0.5)
        vis = Text("Area split \u21d4 distribute", font_size=34).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(vis), run_time=0.75)
        self.wait(d[8] - 1.25)

        self.play(FadeOut(vis), run_time=0.5)
        tip = Text("Outer factor hits each inner term", font_size=32, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(tip), run_time=0.75)
        self.wait(d[9] - 1.25)

        self.play(
            FadeOut(tip),
            FadeOut(formula),
            FadeOut(whole),
            FadeOut(split),
            FadeOut(wlab),
            FadeOut(hlab),
            FadeOut(al),
            FadeOut(br),
            run_time=0.5,
        )
        self.wait(0.5)
