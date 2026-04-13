from manim import *


class Pattern235Scene(Scene):
    D = [6.2, 4.7, 6.12, 5.3, 5.67, 5.45, 5.23, 5.38, 5.38, 5.53]

    def construct(self):
        d = self.D

        t0 = Text("Patterns", font_size=48, color=PURPLE_B)
        self.play(Write(t0), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(FadeOut(t0), run_time=0.5)
        dots = VGroup(
            Dot(color=RED, radius=0.22),
            Dot(color=BLUE, radius=0.22),
            Dot(color=RED, radius=0.22),
            Dot(color=BLUE, radius=0.22),
            Dot(color=RED, radius=0.22),
        ).arrange(RIGHT, buff=0.45)
        dots.shift(UP * 0.3)
        self.play(FadeIn(dots), run_time=1.0)
        self.wait(d[1] - 1.0 - 0.5)

        pred = Dot(color=BLUE, radius=0.22).next_to(dots, RIGHT, buff=0.45)
        q = Text("Next?", font_size=30, color=YELLOW).next_to(pred, UP, buff=0.15)
        self.play(FadeIn(pred), FadeIn(q), run_time=0.85)
        self.wait(d[2] - 0.85 - 0.5)

        self.play(FadeOut(dots), FadeOut(pred), FadeOut(q), run_time=0.5)
        circ = lambda: Circle(radius=0.28, color=YELLOW, fill_opacity=0.85)
        sq = lambda: Square(side_length=0.56, color=ORANGE, fill_opacity=0.85)
        tri = lambda: Triangle(color=GREEN, fill_opacity=0.85).scale(0.32)
        shapes = VGroup(circ(), sq(), tri(), circ(), sq()).arrange(RIGHT, buff=0.5)
        shapes.shift(UP * 0.2)
        self.play(FadeIn(shapes), run_time=1.0)
        self.wait(d[3] - 1.0 - 0.5)

        nxt = tri().next_to(shapes, RIGHT, buff=0.5)
        self.play(FadeIn(nxt), run_time=0.75)
        self.wait(d[4] - 0.75 - 0.5)

        self.play(FadeOut(shapes), FadeOut(nxt), run_time=0.5)
        rc = Circle(radius=0.26, color=RED, fill_opacity=0.9)
        bs = Square(side_length=0.52, color=BLUE, fill_opacity=0.9)
        row = VGroup(rc, bs, rc.copy()).arrange(RIGHT, buff=0.55)
        row.shift(UP * 0.2)
        self.play(FadeIn(row), run_time=1.0)
        self.wait(d[5] - 1.0 - 0.5)

        n2 = Square(side_length=0.52, color=BLUE, fill_opacity=0.9).next_to(row, RIGHT, buff=0.55)
        self.play(FadeIn(n2), run_time=0.75)
        self.wait(d[6] - 0.75 - 0.5)

        self.play(FadeOut(row), FadeOut(n2), run_time=0.5)
        say = Text("Say the pattern out loud!", font_size=34, color=TEAL)
        self.play(Write(say), run_time=1.0)
        self.wait(d[7] - 1.0 - 0.5)

        self.play(FadeOut(say), run_time=0.5)
        ev = Text("Tiles, beads, clapping… patterns!", font_size=32, color=PINK)
        self.play(FadeIn(ev), run_time=0.85)
        self.wait(d[8] - 0.85 - 0.5)

        self.play(FadeOut(ev), run_time=0.5)
        end = Text("Find the repeat, guess next!", font_size=34, color=GOLD)
        self.play(Write(end), run_time=1.0)
        self.wait(d[9] - 1.0 - 0.5)

        self.play(FadeOut(end), run_time=0.5)
        self.wait(0.5)
