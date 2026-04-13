from manim import *


class ShellMethod121Scene(Scene):
    D = [6.34, 6.82, 6.99, 7.27, 7.11, 6.36, 6.60, 7.42, 6.34, 5.42]

    def construct(self):
        d = self.D
        title = Text("Shell method", font_size=40, weight=BOLD).to_edge(UP)

        axis_line = DashedLine(UP * 2.2 + LEFT * 2.8, DOWN * 2.2 + LEFT * 2.8, color=YELLOW)
        ax_lab = Text("axis", font_size=24, color=YELLOW).next_to(axis_line, LEFT, buff=0.1)

        shells = VGroup()
        for i, (w, c) in enumerate([(0.5, BLUE), (0.85, TEAL), (1.15, GREEN), (1.45, GOLD)]):
            arc = Arc(radius=0.6 + i * 0.45, start_angle=-PI / 2.5, angle=PI / 1.25, color=c, stroke_width=3)
            arc.shift(LEFT * 2.8 + RIGHT * (0.6 + i * 0.45))
            shells.add(arc)

        strip = Rectangle(width=0.35, height=1.8, color=RED, fill_opacity=0.4, stroke_width=2).shift(RIGHT * 0.2)
        h_lab = MathTex(r"h(x)", font_size=28, color=RED).next_to(strip, RIGHT, buff=0.1)
        r_brace = Brace(strip, direction=UP, buff=0.05)
        r_tex = MathTex(r"r", font_size=26).next_to(r_brace, UP, buff=0.08)

        form = MathTex(r"V \approx \int 2\pi r\,h\,dr", font_size=32).to_edge(DOWN, buff=0.5)
        alt = Text("Cylindrical shells nest around the axis", font_size=26).next_to(form, UP, buff=0.2)

        self.play(Write(title), run_time=0.5)
        self.play(Create(axis_line), Write(ax_lab), run_time=0.5)
        self.wait(max(0, d[0] - 1.0))

        self.play(Create(shells), run_time=0.5)
        self.play(Indicate(shells, scale_factor=1.02), run_time=0.5)
        self.wait(max(0, d[1] - 1.0))

        self.play(FadeIn(strip), Write(h_lab), run_time=0.5)
        self.play(GrowFromCenter(r_brace), Write(r_tex), run_time=0.5)
        self.wait(max(0, d[2] - 1.0))

        self.play(Write(form), run_time=0.5)
        self.play(Indicate(form[0][4:11], scale_factor=1.05), run_time=0.5)
        self.wait(max(0, d[3] - 1.0))

        self.play(Write(alt), run_time=0.5)
        self.wait(max(0, d[4] - 0.5))

        self.play(FadeOut(alt), run_time=0.5)
        onion = Text("Concentric layers like an onion", font_size=28, color=ORANGE).next_to(form, UP, buff=0.2)
        self.play(Write(onion), run_time=0.5)
        self.wait(max(0, d[5] - 1.0))

        self.play(shells.animate.set_stroke(width=5), run_time=0.5)
        self.play(shells.animate.set_stroke(width=3), run_time=0.5)
        self.wait(max(0, d[6] - 1.0))

        self.play(FadeOut(onion), run_time=0.5)
        pick = Text("Shells help when disks need split radii", font_size=24).next_to(form, UP, buff=0.2)
        self.play(Write(pick), run_time=0.5)
        self.wait(max(0, d[7] - 0.5))

        self.play(FadeOut(pick), run_time=0.5)
        samevol = Text("Same volume, different slicing", font_size=26, color=GREEN).next_to(form, UP, buff=0.2)
        self.play(Write(samevol), run_time=0.5)
        self.wait(max(0, d[8] - 0.5))

        mem = Text("2 pi times radius times height", font_size=28).to_edge(DOWN, buff=0.12)
        self.play(FadeIn(mem), run_time=0.5)
        self.wait(max(0, d[9] - 2.5))
        self.play(
            FadeOut(
                VGroup(title, axis_line, ax_lab, shells, strip, h_lab, r_brace, r_tex, form, samevol, mem)
            ),
            run_time=0.5,
        )
        self.wait(0.5)
