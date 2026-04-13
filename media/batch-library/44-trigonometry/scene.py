from manim import *
import numpy as np


class SineWaveTimeSyncedScene(Scene):
    D = [4.704, 4.608, 6.024, 6.024, 5.424, 5.136, 4.656, 5.76]
    SIL = {"0": 0.5, "1": 0.5, "2": 0.5, "3": 0.5, "4": 0.5, "5": 0.5, "6": 0.55}

    def seg_done(self, i, d, elapsed, *to_fade):
        sil = self.SIL.get(str(i))
        fade_rt = 0.55 if sil is None else sil
        if sil is None:
            if to_fade:
                self.wait(max(0.12, d[i] - elapsed - fade_rt))
                self.play(FadeOut(VGroup(*to_fade)), run_time=fade_rt)
            else:
                self.wait(max(0.12, d[i] - elapsed))
        else:
            self.wait(max(0.12, d[i] - elapsed))
            if to_fade:
                self.play(FadeOut(VGroup(*to_fade)), run_time=fade_rt)
            else:
                self.wait(sil)

    def construct(self):
        d = self.D
        omega = 1.2

        # seg 0
        t0 = 0.0
        title = Text("Sine as a function of time", font_size=40, color=GOLD).to_edge(UP, buff=0.32)
        sub = Text("Let the horizontal axis be time t", font_size=28, color=WHITE)
        sub.next_to(title, DOWN, buff=0.32)
        self.play(Write(title), run_time=1.0)
        self.play(FadeIn(sub), run_time=0.85)
        t0 += 1.85
        self.seg_done(0, d, t0, title, sub)

        # seg 1
        t1 = 0.0
        axes = Axes(
            x_range=[0, 5.5, 1],
            y_range=[-1.6, 1.6, 0.5],
            x_length=10,
            y_length=4,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(UP * 0.15)
        axes_labels = axes.get_axis_labels(x_label="t", y_label="y")
        wave = axes.plot(lambda t: np.sin(omega * t), x_range=[0, 5.5], color=BLUE, stroke_width=3)
        cap1 = Text("Height oscillates smoothly up and down", font_size=26, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Create(axes), Write(axes_labels), run_time=1.5)
        t1 += 1.5
        self.play(Create(wave), Write(cap1), run_time=1.2)
        t1 += 1.2
        self.seg_done(1, d, t1, cap1)

        # seg 2 — moving dot
        t2 = 0.0
        dot = Dot(color=GREEN, radius=0.1)
        dot.move_to(axes.c2p(0, 0))
        cap2 = Text("A dot rides the wave: right in time, up and down in height", font_size=24, color=WHITE)
        cap2.to_edge(DOWN, buff=0.32)
        self.play(FadeIn(dot), Write(cap2), run_time=1.2)
        t2 += 1.2
        self.play(
            MoveAlongPath(dot, wave, rate_func=linear),
            run_time=2.6,
        )
        t2 += 2.6
        self.play(FadeOut(dot), run_time=0.35)
        t2 += 0.35
        self.seg_done(2, d, t2, cap2)

        # seg 3 — period
        t3 = 0.0
        T = 2 * PI / omega
        p1 = axes.c2p(0, 0)
        p2 = axes.c2p(T, 0)
        brace_line = DoubleArrow(p1, p2, buff=0, color=YELLOW, stroke_width=3)
        per_lbl = Text("One full cycle — the period", font_size=26, color=YELLOW).next_to(brace_line, UP, buff=0.2)
        cap3 = Text("After one period the pattern repeats", font_size=26, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Create(brace_line), Write(per_lbl), run_time=1.3)
        t3 += 1.3
        self.play(Write(cap3), run_time=1.0)
        t3 += 1.0
        self.play(Indicate(wave, color=BLUE, scale_factor=1.01), run_time=1.0)
        t3 += 1.0
        self.seg_done(3, d, t3, brace_line, per_lbl, cap3)

        # seg 4 — frequency
        t4 = 0.0
        self.play(FadeOut(wave), run_time=0.4)
        t4 += 0.4
        w_fast = axes.plot(lambda t: np.sin(2.2 * omega * t), x_range=[0, 5.5], color=RED, stroke_width=3)
        cap4 = Text("Bigger ω packs more cycles in — higher frequency", font_size=24, color=WHITE)
        cap4.to_edge(DOWN, buff=0.35)
        self.play(Create(w_fast), Write(cap4), run_time=1.5)
        t4 += 1.5
        self.play(Indicate(w_fast, color=ORANGE), run_time=1.0)
        t4 += 1.0
        self.seg_done(4, d, t4, w_fast, cap4)

        # seg 5 — reverse / phase idea
        t5 = 0.0
        w_rev = axes.plot(lambda t: np.sin(omega * (-t + 2.5)), x_range=[0, 5.5], color=PURPLE, stroke_width=3)
        cap5 = Text("Reverse the input and the motion walks the other way", font_size=24, color=WHITE)
        cap5.to_edge(DOWN, buff=0.35)
        self.play(Create(w_rev), Write(cap5), run_time=1.5)
        t5 += 1.5
        self.play(Indicate(w_rev, color=YELLOW), run_time=1.0)
        t5 += 1.0
        self.seg_done(5, d, t5, w_rev, cap5)

        # seg 6 — phase shift
        t6 = 0.0
        w_ph = axes.plot(lambda t: np.sin(omega * t + 1.1), x_range=[0, 5.5], color=TEAL, stroke_width=3)
        cap6 = Text("A phase shift slides where the wave starts at t = 0", font_size=24, color=WHITE)
        cap6.to_edge(DOWN, buff=0.35)
        self.play(Create(w_ph), Write(cap6), run_time=1.4)
        t6 += 1.4
        self.play(Indicate(w_ph, color=GOLD), run_time=0.85)
        t6 += 0.85
        self.seg_done(6, d, t6, w_ph, cap6)

        # seg 7
        t7 = 0.0
        self.play(FadeOut(axes), FadeOut(axes_labels), run_time=0.65)
        t7 += 0.65
        fin = MathTex(r"y = \sin(\omega t)", font_size=44, color=GOLD).move_to(UP * 0.45)
        fin2 = Text("Classic model for smooth periodic motion in time", font_size=26, color=WHITE)
        fin2.next_to(fin, DOWN, buff=0.5)
        self.play(Write(fin), run_time=1.3)
        t7 += 1.3
        self.play(Write(fin2), run_time=1.1)
        t7 += 1.1
        self.seg_done(7, d, t7, fin, fin2)
