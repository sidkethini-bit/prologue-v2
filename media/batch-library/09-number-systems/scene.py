from manim import *
import numpy as np

class ModularArithmeticScene(Scene):
    D = [7.08, 7.78, 4.63, 7.73, 4.85, 5.47, 6.96, 6.46]

    def construct(self):
        d = self.D

        title = Text("Modular Arithmetic", font_size=48, color=BLUE)
        sub = Text("Clock Math", font_size=28, color=GREY_B).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(sub), run_time=3.0)
        self.wait(d[0] - 3.0)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.5)

        # seg_01: "Think of a clock."
        clock_circle = Circle(radius=2, color=WHITE, stroke_width=2)
        clock_nums = VGroup()
        for i in range(1, 13):
            angle = PI / 2 - i * TAU / 12
            pos = 2.4 * np.array([np.cos(angle), np.sin(angle), 0])
            clock_nums.add(MathTex(str(i), font_size=24).move_to(pos))
        center_dot = Dot(ORIGIN, color=YELLOW, radius=0.05)
        hand = Arrow(ORIGIN, 1.5 * UP, buff=0, color=YELLOW, stroke_width=2)
        self.play(Create(clock_circle), FadeIn(clock_nums), FadeIn(center_dot), Create(hand), run_time=3.0)
        self.play(Rotate(hand, angle=-TAU, about_point=ORIGIN), run_time=3.0)
        self.wait(d[1] - 6.0)
        self.wait(0.6)

        # seg_02: "13 mod 12 = 1"
        eq = MathTex(r"13 \mod 12 = 1", font_size=36, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(Write(eq), run_time=2.0)
        self.wait(d[2] - 2.0)

        # seg_03: "Modulo five: 0,1,2,3,4 then back to 0."
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        mod5_circle = Circle(radius=1.8, color=YELLOW, stroke_width=2)
        mod5_nums = VGroup()
        for i in range(5):
            angle = PI / 2 - i * TAU / 5
            pos = 2.2 * np.array([np.cos(angle), np.sin(angle), 0])
            mod5_nums.add(MathTex(str(i), font_size=32, color=YELLOW).move_to(pos))
        mod5_label = Text("mod 5", font_size=28, color=YELLOW).to_edge(UP, buff=0.4)
        self.play(Create(mod5_circle), FadeIn(mod5_nums), FadeIn(mod5_label), run_time=3.0)

        dot_tracker = Dot(color=GREEN, radius=0.12).move_to(mod5_nums[0])
        self.play(FadeIn(dot_tracker), run_time=0.5)
        for i in range(1, 6):
            self.play(dot_tracker.animate.move_to(mod5_nums[i % 5]), run_time=0.5)
        self.wait(d[3] - 6.0)
        self.wait(0.5)

        # seg_04: "7 mod 5 = 2"
        eq2 = MathTex(r"7 \mod 5 = 2", font_size=36, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(Write(eq2), dot_tracker.animate.move_to(mod5_nums[2]), run_time=2.5)
        self.wait(d[4] - 2.5)

        # seg_05: "20 mod 5 = 0"
        self.play(FadeOut(eq2), run_time=0.3)
        eq3 = MathTex(r"20 \mod 5 = 0", font_size=36, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(Write(eq3), dot_tracker.animate.move_to(mod5_nums[0]), run_time=2.5)
        self.wait(d[5] - 2.8)
        self.wait(0.8)

        # seg_06: "Congruence property"
        self.play(FadeOut(eq3), FadeOut(dot_tracker), run_time=0.3)
        cong = MathTex(r"a \equiv b \pmod{n}", font_size=38, color=ORANGE).to_edge(DOWN, buff=0.5)
        cong_note = Text("a and b leave the same remainder", font_size=22, color=GREY_B).next_to(cong, DOWN, buff=0.15)
        self.play(Write(cong), FadeIn(cong_note), run_time=3.0)
        self.wait(d[6] - 3.3)

        # seg_07: "Everywhere: crypto, CS, music."
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        takeaway = Text("Modular arithmetic is everywhere", font_size=32, color=BLUE)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.0)
        self.wait(d[7] - 2.6)
        self.play(FadeOut(takeaway), run_time=0.5)
