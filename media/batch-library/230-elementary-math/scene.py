from manim import *


class PerimeterAntScene(Scene):
    D = [6.09, 6.41, 6.17, 6.89, 7.29, 6.41, 6.73, 6.65, 6.97, 6.39]

    def construct(self):
        d = self.D
        title = Text("Perimeter", font_size=44, color=GREEN)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.25)
        self.wait(d[0] - 1.25)

        ant = Dot(color=RED, radius=0.12)
        ant.shift(LEFT * 3.0 + DOWN * 0.2)
        ant_lbl = Text("Tiny ant walks the border", font_size=30, color=RED)
        ant_lbl.next_to(ant, UP, buff=0.25)
        self.play(FadeIn(ant), FadeIn(ant_lbl), run_time=0.75)
        self.wait(d[1] - 0.75)

        u = 0.65
        origin = LEFT * 1.2 + UP * 0.35
        sq = VGroup()
        corners = []
        for dx, dy in [(0, 0), (u, 0), (u, -u), (0, -u)]:
            corners.append(origin + RIGHT * dx + DOWN * dy)
        for a, b in zip(corners, corners[1:] + [corners[0]]):
            sq.add(Line(a, b, color=BLUE, stroke_width=4))
        labels = VGroup(
            Text("1", font_size=28, color=YELLOW).next_to(Line(corners[0], corners[1]), UP, buff=0.08),
            Text("1", font_size=28, color=YELLOW).next_to(Line(corners[1], corners[2]), RIGHT, buff=0.08),
            Text("1", font_size=28, color=YELLOW).next_to(Line(corners[2], corners[3]), DOWN, buff=0.08),
            Text("1", font_size=28, color=YELLOW).next_to(Line(corners[3], corners[0]), LEFT, buff=0.08),
        )
        self.play(Create(sq), Write(labels), run_time=1.5)
        self.wait(d[2] - 1.5)

        self.play(ant.animate.move_to(corners[0]), run_time=0.6)
        self.play(ant.animate.move_to(corners[1]), run_time=0.6)
        self.play(ant.animate.move_to(corners[2]), run_time=0.6)
        self.play(ant.animate.move_to(corners[3]), run_time=0.6)
        self.play(ant.animate.move_to(corners[0]), run_time=0.6)
        self.wait(d[3] - 3.0)

        sum1 = Text("1 + 1 + 1 + 1 = 4 units", font_size=32, color=YELLOW)
        sum1.next_to(sq, DOWN, buff=0.45)
        self.play(Write(sum1), run_time=1.25)
        self.wait(d[4] - 1.25)

        w, h = 1.95, 1.15
        origin2 = RIGHT * 1.35 + UP * 0.25
        rc = [
            origin2,
            origin2 + RIGHT * w,
            origin2 + RIGHT * w + DOWN * h,
            origin2 + DOWN * h,
        ]
        rect = VGroup()
        for a, b in zip(rc, rc[1:] + [rc[0]]):
            rect.add(Line(a, b, color=PURPLE, stroke_width=4))
        self.play(
            FadeOut(ant),
            FadeOut(ant_lbl),
            FadeOut(sq),
            FadeOut(labels),
            FadeOut(sum1),
            run_time=0.75,
        )
        self.wait(d[5] - 0.75 - 1.0)
        self.play(Create(rect), run_time=1.0)

        dims = VGroup(
            Text("3", font_size=28, color=ORANGE).next_to(Line(rc[0], rc[1]), UP, buff=0.1),
            Text("2", font_size=28, color=ORANGE).next_to(Line(rc[1], rc[2]), RIGHT, buff=0.1),
            Text("3", font_size=28, color=ORANGE).next_to(Line(rc[2], rc[3]), DOWN, buff=0.1),
            Text("2", font_size=28, color=ORANGE).next_to(Line(rc[3], rc[0]), LEFT, buff=0.1),
        )
        sum2 = MathTex(r"3+2+3+2=10", font_size=40, color=ORANGE)
        sum2.next_to(rect, DOWN, buff=0.5)
        self.play(Write(dims), Write(sum2), run_time=1.5)
        self.wait(d[6] - 1.5)

        tri_c = DOWN * 1.55 + LEFT * 0.2
        tri = VGroup(
            Line(tri_c + LEFT * 1.0 + UP * 0.1, tri_c + RIGHT * 1.0 + UP * 0.1, color=TEAL, stroke_width=4),
            Line(tri_c + RIGHT * 1.0 + UP * 0.1, tri_c + DOWN * 0.9, color=TEAL, stroke_width=4),
            Line(tri_c + DOWN * 0.9, tri_c + LEFT * 1.0 + UP * 0.1, color=TEAL, stroke_width=4),
        )
        self.play(FadeOut(rect), FadeOut(dims), FadeOut(sum2), run_time=0.5)
        self.play(Create(tri), run_time=1.0)
        self.wait(d[7] - 1.5)

        fence = Text("Perimeter is the fence around the shape", font_size=28, color=WHITE)
        fence.to_edge(DOWN, buff=0.25)
        self.play(FadeIn(fence), run_time=0.75)
        self.wait(d[8] - 0.75)

        real = Text("Frames, tracks, and garden borders use perimeter", font_size=26, color=GRAY)
        real.next_to(fence, UP, buff=0.15)
        self.play(FadeIn(real), Indicate(tri, scale_factor=1.05), run_time=1.0)
        self.wait(d[9] - 1.5)
        self.play(
            FadeOut(title),
            FadeOut(tri),
            FadeOut(fence),
            FadeOut(real),
            run_time=0.5,
        )
        self.wait(0.5)
