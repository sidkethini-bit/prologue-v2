from manim import *


class SubsetsScene(Scene):
    D = [4.65, 5.02, 6.3, 5.4, 6.22, 5.47, 5.7, 4.95, 7.05]

    def construct(self):
        d = self.D
        title = Text("Sets and subsets", font_size=40, color=BLUE)
        self.play(Write(title), run_time=1.5)
        self.wait(d[0] - 1.5)

        self.play(FadeOut(title), run_time=0.35)
        defn = Text("A set gathers distinct elements", font_size=30).to_edge(UP)
        self.play(Write(defn), run_time=1.1)
        self.wait(d[1] - 1.45)

        outer = Circle(radius=2.1, color=BLUE, stroke_width=4)
        big_lbl = Text("universal set U", font_size=26, color=BLUE).next_to(outer, UP, buff=0.15)
        self.play(Create(outer), Write(big_lbl), run_time=1.35)
        self.wait(d[2] - 1.35)

        inner = Circle(radius=1.05, color=YELLOW, stroke_width=4).shift(LEFT * 0.35 + DOWN * 0.15)
        sub_lbl = Text("subset A", font_size=26, color=YELLOW).next_to(inner, DOWN, buff=0.1)
        self.play(Create(inner), Write(sub_lbl), run_time=1.2)
        self.wait(d[3] - 1.2)

        d_in = Dot(inner.get_center() + UP * 0.25 + RIGHT * 0.15, color=WHITE)
        in_txt = Text("in both A and U", font_size=24, color=GREEN).to_edge(DOWN)
        self.play(FadeIn(d_in, scale=0.5), Write(in_txt), run_time=1.15)
        self.wait(d[4] - 1.15)

        d_out = Dot(RIGHT * 1.35 + UP * 0.95, color=RED)
        out_txt = Text("in U but not in A", font_size=24, color=RED).next_to(in_txt, UP, buff=0.2)
        self.play(FadeIn(d_out, scale=0.5), Write(out_txt), run_time=1.25)
        self.wait(d[5] - 1.25)

        self.play(FadeOut(in_txt), FadeOut(out_txt), run_time=0.35)
        mem = Text("Membership: is this element listed in the smaller set?", font_size=26).to_edge(DOWN)
        self.play(Write(mem), Indicate(d_in, color=GREEN), run_time=1.35)
        self.wait(d[6] - 1.35 - 0.35)

        nest = Text("Nested circles show subset inclusion", font_size=28, color=TEAL).to_edge(DOWN)
        self.play(ReplacementTransform(mem, nest), run_time=1.0)
        self.play(Indicate(VGroup(inner, outer), color=TEAL), run_time=0.75)
        self.wait(d[7] - 1.0 - 0.75)

        recap = Text("Every element of A is also an element of U", font_size=28, color=WHITE)
        self.play(FadeOut(defn), FadeOut(big_lbl), FadeOut(sub_lbl), FadeOut(nest), run_time=0.4)
        self.play(Write(recap), run_time=1.2)
        sr = SurroundingRectangle(recap, color=BLUE, buff=0.12)
        self.play(Create(sr), run_time=0.55)
        self.wait(max(0.1, d[8] - 0.4 - 1.2 - 0.55 - 0.5 - 0.5))
        self.play(FadeOut(VGroup(outer, inner, d_in, d_out, recap, sr)), run_time=0.5)
        self.wait(0.5)
