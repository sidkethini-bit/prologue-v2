from manim import *

class FunctionMappingScene(Scene):
    D = [5.42, 8.47, 7.85, 7.13, 7.39, 6.96, 7.15, 9.22, 8.28]

    def construct(self):
        d = self.D

        # seg_00: "A function is a rule …"
        title = Text("Functions", font_size=48, color=BLUE)
        sub = Text("One input → exactly one output", font_size=28, color=GREY_B).next_to(title, DOWN, buff=0.4)
        self.play(Write(title), run_time=2.0)
        self.play(FadeIn(sub, shift=UP * 0.3), run_time=1.5)
        self.wait(d[0] - 3.5)

        self.play(FadeOut(title), FadeOut(sub), run_time=0.6)

        # seg_01: "Let's visualize this … domain … range."
        domain_rect = RoundedRectangle(width=2.2, height=4, corner_radius=0.3, color=BLUE, stroke_width=2).shift(LEFT * 3)
        range_rect = RoundedRectangle(width=2.2, height=4, corner_radius=0.3, color=RED, stroke_width=2).shift(RIGHT * 3)
        d_label = Text("Domain", font_size=26, color=BLUE).next_to(domain_rect, UP, buff=0.2)
        r_label = Text("Range", font_size=26, color=RED).next_to(range_rect, UP, buff=0.2)

        d_dots = VGroup(*[Dot(color=BLUE).move_to(domain_rect.get_center() + UP * (1 - i * 1.0)) for i in range(3)])
        d_texts = VGroup(*[MathTex(str(i + 1), font_size=30).next_to(d_dots[i], LEFT, buff=0.15) for i in range(3)])

        r_dots = VGroup(*[Dot(color=RED).move_to(range_rect.get_center() + UP * (1 - i * 1.0)) for i in range(3)])
        r_texts = VGroup(*[MathTex(str((i + 1) * 2), font_size=30).next_to(r_dots[i], RIGHT, buff=0.15) for i in range(3)])

        self.play(
            Create(domain_rect), Create(range_rect),
            FadeIn(d_label), FadeIn(r_label),
            run_time=2.5,
        )
        self.play(FadeIn(d_dots), FadeIn(d_texts), FadeIn(r_dots), FadeIn(r_texts), run_time=2.5)
        self.wait(d[1] - 5.0)

        # transition
        self.wait(0.8)

        # seg_02: "Watch as arrows connect … f(x) = 2x."
        f_label = MathTex(r"f(x) = 2x", font_size=38, color=YELLOW).to_edge(UP, buff=0.4)
        self.play(Write(f_label), run_time=2.0)
        arrows = VGroup()
        for i in range(3):
            arr = Arrow(d_dots[i].get_right(), r_dots[i].get_left(), buff=0.15, color=YELLOW, stroke_width=2)
            arrows.add(arr)
        self.play(Create(arrows[0]), Create(arrows[1]), Create(arrows[2]), run_time=3.0)
        self.wait(d[2] - 5.0)

        # seg_03: "One maps to two. Two maps to four. Three maps to six."
        for i, (inp, out) in enumerate([(1, 2), (2, 4), (3, 6)]):
            hl = SurroundingRectangle(VGroup(d_texts[i], arrows[i], r_texts[i]), color=GREEN, buff=0.1)
            note = MathTex(f"f({inp}) = {out}", font_size=30, color=GREEN).to_edge(DOWN, buff=0.5 + i * 0.5)
            anim_time = (d[3] - 0.5) / 3
            self.play(Create(hl), Write(note), run_time=anim_time * 0.6)
            self.wait(anim_time * 0.4)
            self.play(FadeOut(hl), run_time=0.15)

        # seg_04: "Every input has exactly one arrow … that's what makes it a function."
        one_arrow_note = Text("Each input → exactly one output", font_size=26, color=GREEN).to_edge(DOWN, buff=0.4)
        self.play(
            *[Indicate(arrows[i], color=GREEN, scale_factor=1.1) for i in range(3)],
            FadeIn(one_arrow_note),
            run_time=3.0,
        )
        self.wait(d[4] - 3.0)

        # transition: clear for non-example
        self.play(
            FadeOut(arrows), FadeOut(f_label), FadeOut(one_arrow_note),
            *[FadeOut(m) for m in self.mobjects if m not in [domain_rect, range_rect, d_label, r_label, d_dots, d_texts, r_dots, r_texts]],
            run_time=0.6,
        )

        # seg_05: "Now let's see a non-example …"
        not_f_label = Text("NOT a function", font_size=36, color=RED_A).to_edge(UP, buff=0.4)
        bad_arrow1 = Arrow(d_dots[0].get_right(), r_dots[0].get_left(), buff=0.15, color=RED_A, stroke_width=2)
        bad_arrow2 = Arrow(d_dots[0].get_right(), r_dots[1].get_left(), buff=0.15, color=RED_A, stroke_width=2)
        self.play(Write(not_f_label), run_time=1.5)
        self.play(Create(bad_arrow1), Create(bad_arrow2), run_time=2.5)
        self.wait(d[5] - 4.0)

        # transition
        self.wait(0.8)

        # seg_06: "That violates the rule …"
        cross = Cross(stroke_color=RED, stroke_width=5).scale(0.5).move_to(d_dots[0])
        violation = Text("One input → two outputs = invalid!", font_size=24, color=RED_A).to_edge(DOWN, buff=0.5)
        self.play(Create(cross), FadeIn(violation), run_time=2.5)
        self.wait(d[6] - 2.5)

        # transition: clear mapping diagram
        self.play(
            *[FadeOut(m) for m in self.mobjects],
            run_time=0.8,
        )

        # seg_07: "Vertical line test …"
        axes = Axes(x_range=[-3, 3, 1], y_range=[-2, 4, 1], x_length=5, y_length=4,
                    axis_config={"include_numbers": True, "font_size": 22}).shift(DOWN * 0.3)
        parabola = axes.plot(lambda x: x ** 2, x_range=[-1.8, 1.8], color=BLUE)
        vline = DashedLine(axes.c2p(1, -2), axes.c2p(1, 4), color=GREEN, stroke_width=2)
        vlt_label = Text("Vertical Line Test", font_size=30, color=GREEN).to_edge(UP, buff=0.4)
        pass_label = Text("Crosses once → IS a function", font_size=22, color=GREEN).to_edge(DOWN, buff=0.4)

        self.play(Create(axes), Create(parabola), run_time=3.0)
        self.play(FadeIn(vlt_label), run_time=1.0)
        self.play(Create(vline), run_time=1.5)
        self.play(FadeIn(pass_label), run_time=1.5)
        self.wait(d[7] - 7.0)

        # transition
        self.wait(0.6)

        # seg_08: "Functions are everywhere …"
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
        takeaway = VGroup(
            Text("Functions are everywhere", font_size=40, color=BLUE),
            Text("The building blocks of mathematics", font_size=28, color=GREY_B),
        ).arrange(DOWN, buff=0.4)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.5)
        self.wait(d[8] - 3.3)

        self.play(FadeOut(takeaway), run_time=0.8)
        self.wait(0.3)
