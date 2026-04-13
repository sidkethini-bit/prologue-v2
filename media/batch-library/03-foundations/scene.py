from manim import *

class RelationsVsFunctionsScene(Scene):
    D = [6.14, 8.16, 9.19, 8.02, 12.02, 7.61, 5.47, 5.18]

    def construct(self):
        d = self.D

        title = Text("Relations vs Functions", font_size=44, color=BLUE)
        self.play(Write(title), run_time=2.5)
        self.wait(d[0] - 2.5)
        self.play(FadeOut(title), run_time=0.6)

        rel_title = Text("Relation", font_size=36, color=ORANGE).to_edge(UP, buff=0.4)
        rel_def = Text("Any set of ordered pairs", font_size=24, color=GREY_B).next_to(rel_title, DOWN, buff=0.2)
        left_rect = RoundedRectangle(width=2, height=3.5, corner_radius=0.2, color=BLUE, stroke_width=2).shift(LEFT * 3)
        right_rect = RoundedRectangle(width=2, height=3.5, corner_radius=0.2, color=RED, stroke_width=2).shift(RIGHT * 3)
        inp_label = Text("Inputs", font_size=22, color=BLUE).next_to(left_rect, UP, buff=0.15)
        out_label = Text("Outputs", font_size=22, color=RED).next_to(right_rect, UP, buff=0.15)
        self.play(FadeIn(rel_title), FadeIn(rel_def), run_time=2.0)
        self.play(Create(left_rect), Create(right_rect), FadeIn(inp_label), FadeIn(out_label), run_time=2.5)
        self.wait(d[1] - 4.5)
        self.wait(0.6)

        l_dots = VGroup(*[Dot(color=BLUE).move_to(left_rect.get_center() + UP * (0.8 - i * 0.8)) for i in range(3)])
        l_nums = VGroup(*[MathTex(str(i + 1), font_size=28).next_to(l_dots[i], LEFT, buff=0.1) for i in range(3)])
        r_dots = VGroup(*[Dot(color=RED).move_to(right_rect.get_center() + UP * (0.8 - i * 0.8)) for i in range(3)])
        r_nums = VGroup(*[MathTex(str(i + 2), font_size=28).next_to(r_dots[i], RIGHT, buff=0.1) for i in range(3)])
        self.play(FadeIn(l_dots), FadeIn(l_nums), FadeIn(r_dots), FadeIn(r_nums), run_time=2.0)
        rel_arrows = VGroup(
            Arrow(l_dots[0].get_right(), r_dots[0].get_left(), buff=0.12, color=ORANGE, stroke_width=2),
            Arrow(l_dots[0].get_right(), r_dots[1].get_left(), buff=0.12, color=ORANGE, stroke_width=2),
            Arrow(l_dots[1].get_right(), r_dots[2].get_left(), buff=0.12, color=ORANGE, stroke_width=2),
        )
        self.play(Create(rel_arrows), run_time=3.0)
        multi_note = Text("1 → 2 AND 1 → 3", font_size=22, color=ORANGE).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(multi_note), run_time=1.5)
        self.wait(d[2] - 6.5)
        self.wait(0.8)

        self.play(FadeOut(rel_arrows), FadeOut(multi_note), FadeOut(rel_title), FadeOut(rel_def), run_time=0.6)
        fn_title = Text("Function", font_size=36, color=GREEN).to_edge(UP, buff=0.4)
        fn_def = Text("Each input → exactly one output", font_size=24, color=GREY_B).next_to(fn_title, DOWN, buff=0.2)
        self.play(FadeIn(fn_title), FadeIn(fn_def), run_time=2.0)
        self.wait(d[3] - 2.6)
        self.wait(0.6)

        r_dots_fn = VGroup(*[Dot(color=RED).move_to(right_rect.get_center() + UP * (0.8 - i * 0.8)) for i in range(3)])
        r_nums_fn = VGroup(*[MathTex(str((i + 1) * 2), font_size=28).next_to(r_dots_fn[i], RIGHT, buff=0.1) for i in range(3)])
        self.play(FadeOut(r_dots), FadeOut(r_nums), run_time=0.3)
        self.play(FadeIn(r_dots_fn), FadeIn(r_nums_fn), run_time=0.5)
        fn_arrows = VGroup()
        per_arrow = (d[4] - 1.5) / 3
        for i in range(3):
            arr = Arrow(l_dots[i].get_right(), r_dots_fn[i].get_left(), buff=0.12, color=GREEN, stroke_width=2)
            fn_arrows.add(arr)
            note = MathTex(f"{i + 1} \\to {(i + 1) * 2}", font_size=26, color=GREEN).to_edge(DOWN, buff=0.5)
            self.play(Create(arr), Write(note), run_time=per_arrow * 0.6)
            self.wait(per_arrow * 0.3)
            self.play(FadeOut(note), run_time=per_arrow * 0.1)

        key_note = Text("Multiple arrows from one input?", font_size=26, color=RED_A).to_edge(DOWN, buff=0.5)
        cross = Cross(stroke_color=RED, stroke_width=4).scale(0.4).next_to(key_note, RIGHT, buff=0.3)
        not_fn = Text("NOT a function!", font_size=26, color=RED_A).next_to(cross, RIGHT, buff=0.2)
        self.play(FadeIn(key_note), run_time=2.0)
        self.play(Create(cross), FadeIn(not_fn), run_time=2.0)
        self.wait(d[5] - 4.0)
        self.wait(0.8)

        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        venn_outer = Circle(radius=2.2, color=ORANGE, stroke_width=2).shift(LEFT * 0.3)
        venn_inner = Circle(radius=1.2, color=GREEN, stroke_width=2, fill_color=GREEN, fill_opacity=0.15).shift(LEFT * 0.3)
        venn_ol = Text("Relations", font_size=26, color=ORANGE).next_to(venn_outer, UP, buff=0.15)
        venn_il = Text("Functions", font_size=22, color=GREEN).move_to(venn_inner)
        self.play(Create(venn_outer), FadeIn(venn_ol), run_time=1.5)
        self.play(Create(venn_inner), FadeIn(venn_il), run_time=1.5)
        self.wait(d[6] - 3.0)

        takeaway = Text("Functions: the well-behaved relations", font_size=28, color=GREY_A).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.0)
        self.wait(d[7] - 2.0)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
        self.wait(0.3)
