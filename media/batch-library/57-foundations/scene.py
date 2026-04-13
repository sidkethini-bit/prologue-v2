from manim import *


class SetBuilderIntervalScene(Scene):
    D = [4.7, 7.48, 5.23, 4.85, 4.33, 6.2, 3.95, 5.0, 5.45, 4.7]

    def construct(self):
        d = self.D

        # seg 0
        title = Text("Two notations, one set", font_size=42, color=BLUE)
        title.to_edge(UP, buff=0.4)
        self.play(Write(title), run_time=1.4)
        self.wait(d[0] - 1.4)

        # seg 1
        sb = MathTex(r"\{", r"x", r"\mid", r"1 < x \leq 4", r"\}", font_size=36)
        sb[1].set_color(YELLOW)
        sb[3].set_color(GREEN)
        sb.next_to(title, DOWN, buff=0.55)
        self.play(Write(sb), run_time=2.8)
        self.wait(d[1] - 2.8)

        # seg 2
        iv = MathTex(r"(", r"1", r",", r"4", r"]", font_size=44, color=ORANGE)
        iv.next_to(sb, DOWN, buff=0.6)
        self.play(Write(iv), run_time=1.5)
        self.wait(d[2] - 1.5)

        # seg 3
        open_note = Text("(  at one: not included", font_size=26, color=RED)
        open_note.to_edge(DOWN, buff=0.85)
        self.play(FadeIn(open_note), run_time=0.9)
        self.play(Indicate(iv[0], scale_factor=1.3), run_time=0.95)
        self.wait(d[3] - 1.85)
        self.play(FadeOut(open_note), run_time=0.35)

        # seg 4
        cl_note = Text("]  at four: included", font_size=26, color=GREEN)
        cl_note.to_edge(DOWN, buff=0.85)
        self.play(FadeIn(cl_note), run_time=0.85)
        self.play(Indicate(iv[4], scale_factor=1.3), run_time=0.95)
        self.wait(d[4] - 1.8)
        self.play(FadeOut(cl_note), run_time=0.35)

        # seg 5
        nl = NumberLine(
            x_range=[0, 5, 1],
            length=8,
            include_numbers=True,
            font_size=22,
        ).shift(DOWN * 1.35)
        p1 = nl.number_to_point(1)
        p4 = nl.number_to_point(4)
        hollow = Circle(radius=0.12, color=RED, stroke_width=3, fill_opacity=0).move_to(p1)
        solid = Dot(p4, radius=0.12, color=GREEN)
        seg = Line(p1, p4, color=YELLOW, stroke_width=6)
        self.play(FadeOut(sb), FadeOut(iv), run_time=0.45)
        self.play(Create(nl), run_time=1.2)
        self.play(Create(hollow), run_time=0.7)
        self.play(Create(solid), run_time=0.65)
        self.play(Create(seg), run_time=0.85)
        self.wait(d[5] - 3.4)
        self.play(FadeOut(title), FadeOut(nl), FadeOut(hollow), FadeOut(solid), FadeOut(seg), run_time=0.5)

        # seg 6
        sb2 = MathTex(r"\{ x \mid 1 < x \leq 4 \}", font_size=38, color=BLUE)
        cond = Text("Rule in words: x between one and four, four allowed", font_size=26, color=GREY_A)
        cond.next_to(sb2, DOWN, buff=0.45)
        self.play(Write(sb2), run_time=1.6)
        self.play(FadeIn(cond), run_time=1.0)
        self.wait(d[6] - 2.6)
        self.play(FadeOut(sb2), FadeOut(cond), run_time=0.4)

        # seg 7
        iv2 = MathTex(r"(1, 4]", font_size=48, color=ORANGE)
        cmpct = Text("Shortest name on the number line", font_size=28, color=WHITE)
        cmpct.next_to(iv2, DOWN, buff=0.4)
        self.play(Write(iv2), run_time=1.1)
        self.play(FadeIn(cmpct), run_time=1.0)
        self.wait(d[7] - 2.1)
        self.play(FadeOut(iv2), FadeOut(cmpct), run_time=0.4)

        # seg 8
        guide = VGroup(
            Text("( or )  →  endpoint excluded", font_size=26, color=RED),
            Text("[ or ]  →  endpoint included", font_size=26, color=GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        guide.move_to(ORIGIN)
        self.play(Write(guide[0]), run_time=1.2)
        self.play(Write(guide[1]), run_time=1.15)
        self.wait(d[8] - 2.35)
        self.play(FadeOut(guide), run_time=0.45)

        # seg 9
        same = Text("(1, 4] and the set-builder form match", font_size=30, color=GOLD)
        same.move_to(ORIGIN)
        self.play(Write(same), run_time=1.6)
        self.wait(d[9] - 1.6)
        self.play(FadeOut(same), run_time=0.45)

        self.wait(0.5)
