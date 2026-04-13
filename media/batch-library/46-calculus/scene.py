from manim import *
import numpy as np


class LimitsApproachSyncedScene(Scene):
    D = [5.424, 5.352, 5.232, 5.136, 4.392, 6.024, 5.688, 6.384]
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

        # seg 0
        t0 = 0.0
        title = Text("Limits", font_size=44, color=GOLD).to_edge(UP, buff=0.35)
        sub = Text("What value does the output approach as x nears a target?", font_size=26, color=WHITE)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(Write(title), run_time=1.0)
        self.play(FadeIn(sub), run_time=1.1)
        t0 += 2.1
        self.seg_done(0, d, t0, title, sub)

        # seg 1
        t1 = 0.0
        fn = MathTex(r"f(x)=\dfrac{x^2-4}{x-2}", font_size=38, color=BLUE).move_to(UP * 2.6)
        cap = Text("Undefined at x = 2, yet a limit may still exist", font_size=26, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(fn), run_time=1.4)
        t1 += 1.4
        self.play(Write(cap), run_time=1.0)
        t1 += 1.0
        hole_note = Text("Hole ≠ “no limit”", font_size=28, color=YELLOW).next_to(fn, DOWN, buff=0.45)
        self.play(Write(hole_note), run_time=0.9)
        t1 += 0.9
        self.seg_done(1, d, t1, cap, hole_note)

        # seg 2
        t2 = 0.0
        cap2 = Text("Approach from the left and from the right", font_size=28, color=WHITE).to_edge(DOWN, buff=0.35)
        axes = Axes(x_range=[0.5, 3.2, 0.5], y_range=[3, 5.5, 0.5], x_length=7, y_length=3.8, axis_config={"include_numbers": True, "font_size": 22})
        axes.shift(LEFT * 0.2 + DOWN * 0.25)
        gL = axes.plot(lambda x: x + 2, x_range=[0.6, 1.98], color=BLUE, stroke_width=3)
        gR = axes.plot(lambda x: x + 2, x_range=[2.02, 3.0], color=RED, stroke_width=3)
        open_h = Circle(radius=0.09, color=YELLOW, stroke_width=3).move_to(axes.c2p(2, 4))
        self.play(Write(cap2), run_time=0.9)
        t2 += 0.9
        self.play(Create(axes), run_time=1.0)
        t2 += 1.0
        self.play(Create(gL), Create(gR), Create(open_h), run_time=1.2)
        t2 += 1.2
        self.seg_done(2, d, t2, cap2)

        # seg 3
        t3 = 0.0
        dL = Dot(axes.c2p(1.5, 3.5), color=BLUE, radius=0.08)
        dR = Dot(axes.c2p(2.5, 4.5), color=RED, radius=0.08)
        cap3 = Text("If both sides target the same y, that number is the limit", font_size=24, color=WHITE)
        cap3.to_edge(DOWN, buff=0.32)
        self.play(FadeIn(dL), FadeIn(dR), Write(cap3), run_time=1.2)
        t3 += 1.2
        self.play(dL.animate.move_to(axes.c2p(1.95, 3.95)), dR.animate.move_to(axes.c2p(2.05, 4.05)), run_time=1.2)
        t3 += 1.2
        tgt = MathTex(r"y \to 4", font_size=36, color=GREEN).next_to(open_h, UR, buff=0.15)
        self.play(Write(tgt), run_time=0.9)
        t3 += 0.9
        self.seg_done(3, d, t3, cap3, dL, dR, tgt)

        # seg 4
        t4 = 0.0
        cap4 = Text("A hole in the graph does not kill the limit", font_size=28, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap4), run_time=1.0)
        t4 += 1.0
        self.play(Indicate(open_h, color=YELLOW, scale_factor=1.15), run_time=1.0)
        t4 += 1.0
        self.play(Indicate(VGroup(gL, gR), color=GREEN, scale_factor=1.01), run_time=1.0)
        t4 += 1.0
        self.seg_done(4, d, t4, cap4)

        # seg 5
        t5 = 0.0
        self.play(FadeOut(axes), FadeOut(gL), FadeOut(gR), FadeOut(open_h), FadeOut(fn), run_time=0.55)
        t5 += 0.55
        s1 = MathTex(r"\dfrac{x^2-4}{x-2} = \dfrac{(x-2)(x+2)}{x-2}", font_size=34, color=WHITE).move_to(UP * 1.0)
        s2 = MathTex(r"= x + 2 \quad (x \neq 2)", font_size=36, color=GREEN).next_to(s1, DOWN, buff=0.45)
        cap5 = Text("Factor and cancel the removable part — then substitute", font_size=24, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(s1), run_time=1.4)
        t5 += 1.4
        self.play(Write(s2), run_time=1.2)
        t5 += 1.2
        self.play(Write(cap5), run_time=1.0)
        t5 += 1.0
        self.seg_done(5, d, t5, s1, s2, cap5)

        # seg 6
        t6 = 0.0
        cap6 = Text("Limits capture trend and nearness — not only the single-point value", font_size=24, color=WHITE)
        cap6.to_edge(DOWN, buff=0.32)
        idea = VGroup(
            Text("Trend: where outputs head", font_size=28, color=BLUE),
            Text("Nearness: ignore the exact x if shared limit agrees", font_size=26, color=YELLOW),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(UP * 0.35)
        self.play(Write(idea), run_time=1.5)
        t6 += 1.5
        self.play(Write(cap6), run_time=1.1)
        t6 += 1.1
        self.seg_done(6, d, t6, idea, cap6)

        # seg 7
        t7 = 0.0
        bridge = Text("This picture feeds continuity, derivatives, and the rest of calculus", font_size=26, color=WHITE)
        bridge.move_to(UP * 0.9)
        lim = MathTex(r"\lim_{x\to 2}\dfrac{x^2-4}{x-2} = 4", font_size=40, color=GOLD).move_to(DOWN * 0.35)
        self.play(Write(bridge), run_time=1.4)
        t7 += 1.4
        self.play(Write(lim), run_time=1.3)
        t7 += 1.3
        self.seg_done(7, d, t7, bridge, lim)
