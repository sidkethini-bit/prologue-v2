from manim import *
import numpy as np


class AmplitudeSyncedScene(Scene):
    D = [4.032, 5.808, 5.616, 5.376, 5.256, 5.496, 5.208, 5.472]
    SIL = {"0": 0.5, "1": 0.5, "2": 0.5, "3": 0.5, "4": 0.5, "5": 0.5, "6": 0.55}

    def seg_done(self, i, d, elapsed, *to_fade):
        """Fill segment i, then fade out using silence duration (no extra tail time)."""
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
        title = Text("Amplitude", font_size=44, color=GOLD).to_edge(UP, buff=0.35)
        sub = Text("Vertical stretch of a sine wave", font_size=28, color=WHITE)
        sub.next_to(title, DOWN, buff=0.35)
        self.play(Write(title), run_time=1.1)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=1.0)
        t0 += 2.1
        self.seg_done(0, d, t0, title, sub)

        # seg 1
        t1 = 0.0
        axes = Axes(
            x_range=[-TAU, TAU, PI / 2],
            y_range=[-1.6, 1.6, 0.5],
            x_length=10,
            y_length=4.2,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(UP * 0.2)
        ax_l = axes.get_axis_labels(x_label="x", y_label="y")
        wave1 = axes.plot(lambda x: np.sin(x), color=BLUE, stroke_width=3)
        lbl1 = MathTex(r"y=\sin x", font_size=36, color=BLUE).to_corner(UR).shift(LEFT * 0.3 + DOWN * 0.4)
        cap = Text("Parent sine stays between −1 and 1", font_size=26, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Create(axes), Write(ax_l), run_time=1.8)
        t1 += 1.8
        self.play(Create(wave1), Write(lbl1), run_time=1.4)
        t1 += 1.4
        self.play(Write(cap), run_time=1.0)
        t1 += 1.0
        self.seg_done(1, d, t1, cap)

        # seg 2
        t2 = 0.0
        wave2 = axes.plot(lambda x: 1.6 * np.sin(x), color=GREEN, stroke_width=3)
        arr = MathTex(r"\times A", font_size=40, color=GREEN).next_to(lbl1, DOWN, aligned_edge=RIGHT)
        note = Text("Peaks at +A, valleys at −A", font_size=26, color=GREEN).to_edge(DOWN, buff=0.35)
        brace_h = Line(axes.c2p(PI / 2, 1.6), axes.c2p(PI / 2, -1.6), color=YELLOW, stroke_width=2)
        self.play(Create(wave2), Write(arr), run_time=1.5)
        t2 += 1.5
        self.play(Write(note), run_time=1.0)
        t2 += 1.0
        self.play(Create(brace_h), run_time=0.9)
        t2 += 0.9
        self.seg_done(2, d, t2, note, brace_h)

        # seg 3
        t3 = 0.0
        self.play(FadeOut(wave2), FadeOut(arr), run_time=0.5)
        t3 += 0.5
        w_tall = axes.plot(lambda x: 1.45 * np.sin(x), color=RED, stroke_width=3)
        w_flat = axes.plot(lambda x: 0.45 * np.sin(x), color=ORANGE, stroke_width=3)
        lt = Tex(r"$A$ large", font_size=30, color=RED).move_to(axes.c2p(2.2, 1.35))
        lf = Tex(r"$A$ small", font_size=30, color=ORANGE).move_to(axes.c2p(-2.5, -0.95))
        self.play(Create(w_tall), Write(lt), run_time=1.2)
        t3 += 1.2
        self.play(Create(w_flat), Write(lf), run_time=1.2)
        t3 += 1.2
        cmp_txt = Text("Larger A: taller waves. Smaller A: flatter swing.", font_size=24, color=WHITE)
        cmp_txt.to_edge(DOWN, buff=0.35)
        self.play(Write(cmp_txt), run_time=1.1)
        t3 += 1.1
        self.seg_done(3, d, t3, w_tall, w_flat, lt, lf, cmp_txt)

        # seg 4
        t4 = 0.0
        mid = DashedLine(axes.c2p(-TAU, 0), axes.c2p(TAU, 0), color=GRAY, stroke_width=2)
        mid_lbl = Text("Midline on the x-axis (no vertical shift)", font_size=26, color=GRAY)
        mid_lbl.to_edge(DOWN, buff=0.35)
        self.play(Create(mid), Write(mid_lbl), run_time=1.6)
        t4 += 1.6
        self.play(Indicate(wave1, color=YELLOW, scale_factor=1.02), run_time=1.2)
        t4 += 1.2
        self.seg_done(4, d, t4, mid, mid_lbl)

        # seg 5
        t5 = 0.0
        bars = VGroup(*[
            Rectangle(width=0.35, height=0.4 + 0.35 * k, fill_opacity=0.85, color=interpolate_color(BLUE, RED, k / 4))
            for k in range(5)
        ]).arrange(RIGHT, buff=0.18).move_to(UP * 1.2)
        vol = Text("Like turning up volume: bigger A, bolder motion", font_size=26, color=WHITE)
        vol.to_edge(DOWN, buff=0.35)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.15), run_time=1.8)
        t5 += 1.8
        self.play(Write(vol), run_time=1.1)
        t5 += 1.1
        self.seg_done(5, d, t5, bars, vol)

        # seg 6
        t6 = 0.0
        self.play(FadeOut(wave1), FadeOut(lbl1), run_time=0.5)
        t6 += 0.5
        a1 = axes.plot(lambda x: np.sin(2 * x), color=BLUE, stroke_width=3)
        a2 = axes.plot(lambda x: 0.5 * np.sin(2 * x), color=PURPLE, stroke_width=3)
        same = Text("Same repetition along x — amplitude only changes height", font_size=24, color=WHITE)
        same.to_edge(DOWN, buff=0.35)
        self.play(Create(a1), run_time=1.0)
        t6 += 1.0
        self.play(Create(a2), Write(same), run_time=1.3)
        t6 += 1.3
        self.seg_done(6, d, t6, a1, a2, same)

        # seg 7
        t7 = 0.0
        self.play(FadeOut(axes), FadeOut(ax_l), run_time=0.6)
        t7 += 0.6
        fin = MathTex(r"y = A\sin x", font_size=48, color=GOLD)
        fin.move_to(UP * 0.6)
        explain = Text("Vertical scale factor A multiplies every output of sine", font_size=26, color=WHITE)
        explain.next_to(fin, DOWN, buff=0.55)
        self.play(Write(fin), run_time=1.4)
        t7 += 1.4
        self.play(Write(explain), run_time=1.2)
        t7 += 1.2
        self.seg_done(7, d, t7, fin, explain)
