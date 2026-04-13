from manim import *


class DiskWasher120Scene(Scene):
    D = [6.24, 7.39, 7.13, 6.84, 7.23, 6.55, 6.31, 6.24, 6.22, 6.84]

    def construct(self):
        d = self.D
        title = Text("Disk and washer method", font_size=38, weight=BOLD).to_edge(UP)

        axis = NumberLine(x_range=[0, 5, 1], length=6, include_numbers=True, font_size=22).shift(DOWN * 1.8 + LEFT * 0.2)
        region = Polygon(
            axis.n2p(1) + UP * 0.05,
            axis.n2p(3) + UP * 0.05,
            axis.n2p(3) + UP * 1.4,
            axis.n2p(1) + UP * 1.4,
            color=BLUE,
            fill_opacity=0.35,
            stroke_width=2,
        )
        axis_rot = Text("Axis of revolution", font_size=26, color=YELLOW).next_to(axis, DOWN, buff=0.25)

        disk = Ellipse(width=1.6, height=0.45, color=GREEN, fill_opacity=0.5).move_to(axis.n2p(2) + UP * 2.0)
        disk_lab = MathTex(r"\pi R(x)^2", font_size=30, color=GREEN).next_to(disk, UP, buff=0.1)

        outer = Ellipse(width=2.2, height=0.5, color=GREEN, fill_opacity=0.25, stroke_width=3).move_to(axis.n2p(2.5) + UP * 2.45)
        inner = Ellipse(width=1.0, height=0.35, color=BLACK, fill_opacity=1, stroke_width=2).move_to(axis.n2p(2.5) + UP * 2.45)
        wash_lab = MathTex(r"\pi(R^2-r^2)", font_size=28, color=GREEN).next_to(outer, UP, buff=0.15)

        integ = MathTex(r"V=\int \pi R(x)^2\,dx", font_size=32).to_edge(DOWN, buff=0.5)

        self.play(Write(title), run_time=0.5)
        self.play(Create(axis), Write(axis_rot), run_time=0.5)
        self.wait(max(0, d[0] - 1.0))

        self.play(FadeIn(region), run_time=0.5)
        self.play(Indicate(region, scale_factor=1.02), run_time=0.5)
        self.wait(max(0, d[1] - 1.0))

        self.play(FadeIn(disk), Write(disk_lab), run_time=0.5)
        self.play(Rotate(disk, angle=PI / 6, about_point=disk.get_center()), run_time=0.5)
        self.wait(max(0, d[2] - 1.0))

        self.play(Write(integ), run_time=0.5)
        self.play(Indicate(integ, scale_factor=1.03), run_time=0.5)
        self.wait(max(0, d[3] - 1.0))

        self.play(FadeOut(disk), FadeOut(disk_lab), run_time=0.5)
        self.play(FadeIn(outer), FadeIn(inner), Write(wash_lab), run_time=0.5)
        self.wait(max(0, d[4] - 1.0))

        self.play(Indicate(inner, scale_factor=1.05), run_time=0.5)
        self.play(Indicate(outer, scale_factor=1.05), run_time=0.5)
        self.wait(max(0, d[5] - 1.0))

        spin = Text("Spin the region about the axis", font_size=28).next_to(title, DOWN, buff=0.15)
        self.play(Write(spin), run_time=0.5)
        self.play(Rotate(region, angle=PI / 8, about_point=axis.n2p(0)), run_time=0.5)
        self.wait(max(0, d[6] - 1.0))

        self.play(FadeOut(spin), run_time=0.5)
        ax_note = Text("Pick dx or dy from the axis", font_size=26).next_to(title, DOWN, buff=0.15)
        self.play(Write(ax_note), run_time=0.5)
        self.wait(max(0, d[7] - 0.5))

        same = Text("Same idea: stack circular slices", font_size=28, color=GREEN).move_to(ax_note)
        self.play(ReplacementTransform(ax_note, same), run_time=0.5)
        self.wait(max(0, d[8] - 0.5))

        recipe = MathTex(r"\pi\!\int(\text{radius})^2\,dx", font_size=30).to_edge(DOWN, buff=0.15)
        self.play(FadeIn(recipe), run_time=0.5)
        self.wait(max(0, d[9] - 2.5))
        self.play(
            FadeOut(
                VGroup(title, axis, region, axis_rot, outer, inner, wash_lab, integ, same, recipe)
            ),
            run_time=0.5,
        )
        self.wait(0.5)
