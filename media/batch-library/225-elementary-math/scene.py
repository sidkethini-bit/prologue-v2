from manim import *
import numpy as np


class AnalogClockScene(Scene):
    D = [4.73, 5.93, 5.13, 5.93, 5.77, 4.97, 6.25, 5.53, 6.25, 5.43]

    def hand_angles(self, h, m):
        ha = ((h % 12) + m / 60.0) * TAU / 12
        ma = (m / 60.0) * TAU
        return ha, ma

    def make_hands(self, h, m):
        ha, ma = self.hand_angles(h, m)
        hour = Line(ORIGIN, 1.1 * UP, stroke_width=12, color=YELLOW)
        hour.rotate(-ha, about_point=ORIGIN)
        minute = Line(ORIGIN, 1.55 * UP, stroke_width=6, color=GREEN)
        minute.rotate(-ma, about_point=ORIGIN)
        return VGroup(hour, minute)

    def construct(self):
        d = self.D
        title = Text("Analog clock", font_size=42, color=BLUE)
        title.to_edge(UP)
        face = Circle(radius=2.0, color=BLUE, stroke_width=4)
        face.shift(DOWN * 0.2)
        self.play(Write(title), Create(face), run_time=1.5)
        self.wait(d[0] - 1.5)

        nums = VGroup()
        for num in range(1, 13):
            theta = (num % 12) * TAU / 12
            pos = 2.25 * np.array([np.sin(theta), np.cos(theta), 0]) + face.get_center()
            t = Text(str(num if num != 12 else 12), font_size=32, color=WHITE)
            t.move_to(pos)
            nums.add(t)
        self.play(Write(nums), run_time=1.5)
        self.wait(d[1] - 1.5)

        hands0 = self.make_hands(12, 0)
        hands0.move_to(face.get_center())
        self.play(GrowFromCenter(hands0[0]), run_time=0.75)
        self.wait(d[2] - 0.75)

        self.play(GrowFromCenter(hands0[1]), run_time=0.75)
        self.wait(d[3] - 0.75)

        self.play(Indicate(hands0[1], scale_factor=1.15), run_time=1.0)
        self.wait(d[4] - 1.0)

        hands1 = self.make_hands(4, 0)
        hands1.move_to(face.get_center())
        self.play(Transform(hands0, hands1), run_time=1.25)
        self.wait(d[5] - 1.25)

        hands2 = self.make_hands(3, 0)
        hands2.move_to(face.get_center())
        self.play(Transform(hands0, hands2), run_time=1.25)
        self.wait(d[6] - 1.25)

        lbl = Text("3 o'clock", font_size=36, color=YELLOW)
        lbl.next_to(face, DOWN, buff=0.45)
        self.play(FadeIn(lbl), Indicate(hands0, scale_factor=1.05), run_time=1.0)
        self.wait(d[7] - 1.0)

        hands3 = self.make_hands(3, 30)
        hands3.move_to(face.get_center())
        self.play(Transform(hands0, hands3), FadeOut(lbl), run_time=1.25)
        self.wait(d[8] - 1.25)

        self.play(Indicate(face, scale_factor=1.03), run_time=1.0)
        self.wait(d[9] - 1.5)
        self.play(
            FadeOut(title),
            FadeOut(face),
            FadeOut(nums),
            FadeOut(hands0),
            run_time=0.5,
        )
        self.wait(0.5)
