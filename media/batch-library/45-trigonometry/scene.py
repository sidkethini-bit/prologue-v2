from manim import *
import numpy as np


class TangentSlopeSyncedScene(Scene):
    D = [5.088, 6.168, 5.472, 5.304, 5.232, 6.024, 5.664, 6.096]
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
        axes = Axes(
            x_range=[-1.6, 1.6, 0.5],
            y_range=[-1.6, 1.6, 0.5],
            x_length=5.2,
            y_length=5.2,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(LEFT * 2.05 + UP * 0.15)
        ax_l = axes.get_axis_labels(x_label="x", y_label="y")
        circ = Circle(radius=axes.x_axis.unit_size, color=WHITE, stroke_width=2.5).move_to(axes.c2p(0, 0))
        O = axes.c2p(0, 0)

        # seg 0
        t0 = 0.0
        title = Text("Tangent on the unit circle", font_size=38, color=GOLD).to_edge(UP, buff=0.28)
        sub = MathTex(r"\tan\theta = \dfrac{\sin\theta}{\cos\theta}", font_size=34, color=WHITE)
        sub.next_to(title, DOWN, buff=0.28)
        self.play(Write(title), run_time=1.0)
        self.play(Write(sub), run_time=1.2)
        t0 += 2.2
        self.seg_done(0, d, t0, title, sub)

        # seg 1
        t1 = 0.0
        self.play(Create(axes), Write(ax_l), run_time=1.2)
        t1 += 1.2
        self.play(Create(circ), run_time=1.0)
        t1 += 1.0
        ang = 35 * DEGREES
        P = axes.c2p(np.cos(ang), np.sin(ang))
        dot = Dot(P, color=GREEN, radius=0.08)
        rline = Line(O, P, color=GOLD, stroke_width=3)
        xl = DashedLine(P, axes.c2p(np.cos(ang), 0), color=BLUE, stroke_width=2)
        yl = DashedLine(P, axes.c2p(0, np.sin(ang)), color=RED, stroke_width=2)
        lbl = VGroup(
            MathTex(r"x=\cos\theta", font_size=26, color=BLUE),
            MathTex(r"y=\sin\theta", font_size=26, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT).to_edge(RIGHT, buff=0.35).shift(UP * 0.9)
        self.play(Create(rline), GrowFromCenter(dot), run_time=1.0)
        t1 += 1.0
        self.play(Create(xl), Create(yl), Write(lbl), run_time=1.3)
        t1 += 1.3
        self.seg_done(1, d, t1, lbl)

        # seg 2
        t2 = 0.0
        cap2 = Text("The ratio y over x is the slope through the origin", font_size=24, color=WHITE)
        cap2.to_edge(DOWN, buff=0.32)
        slope_line = Line(O, P, color=YELLOW, stroke_width=2.5)
        self.play(Write(cap2), run_time=1.0)
        t2 += 1.0
        self.play(Create(slope_line), run_time=0.8)
        t2 += 0.8
        self.play(Indicate(VGroup(xl, yl), color=WHITE), run_time=1.0)
        t2 += 1.0
        self.seg_done(2, d, t2, cap2, slope_line)

        # seg 3
        t3 = 0.0
        cap3 = Text("So tangent θ equals that slope of the ray", font_size=26, color=WHITE)
        cap3.to_edge(DOWN, buff=0.35)
        eq3 = MathTex(r"\text{slope} = \dfrac{\sin\theta}{\cos\theta} = \tan\theta", font_size=30, color=YELLOW)
        eq3.to_edge(RIGHT, buff=0.35).shift(UP * 0.1)
        self.play(Write(cap3), run_time=1.0)
        t3 += 1.0
        self.play(Write(eq3), run_time=1.2)
        t3 += 1.2
        self.seg_done(3, d, t3, cap3, eq3)

        # seg 4 — move angle toward pi/2
        t4 = 0.0
        cap4 = Text("As cosine shrinks toward zero, the slope blows up", font_size=24, color=WHITE)
        cap4.to_edge(DOWN, buff=0.35)
        self.play(Write(cap4), run_time=1.0)
        t4 += 1.0
        tracker = ValueTracker(35 * DEGREES)

        def pt():
            a = tracker.get_value()
            return axes.c2p(np.cos(a), np.sin(a))

        r_m = always_redraw(lambda: Line(O, pt(), color=GOLD, stroke_width=3))
        d_m = always_redraw(lambda: Dot(pt(), radius=0.08, color=GREEN))
        x_m = always_redraw(
            lambda: DashedLine(pt(), axes.c2p(np.cos(tracker.get_value()), 0), color=BLUE, stroke_width=2)
        )
        y_m = always_redraw(
            lambda: DashedLine(pt(), axes.c2p(0, np.sin(tracker.get_value())), color=RED, stroke_width=2)
        )
        self.remove(rline, dot, xl, yl)
        self.add(r_m, d_m, x_m, y_m)
        self.play(tracker.animate.set_value(84 * DEGREES), run_time=2.2, rate_func=smooth)
        t4 += 2.2
        self.seg_done(4, d, t4, cap4)

        # seg 5
        t5 = 0.0
        cap5 = Text("Where cosine is zero, tangent is undefined — vertical asymptotes", font_size=22, color=WHITE)
        cap5.to_edge(DOWN, buff=0.3)
        self.play(Write(cap5), run_time=1.4)
        t5 += 1.4
        hole_top = Dot(axes.c2p(0, 1), radius=0.07, color=RED)
        hole_bot = Dot(axes.c2p(0, -1), radius=0.07, color=RED)
        self.play(FadeIn(hole_top), FadeIn(hole_bot), run_time=0.35)
        t5 += 0.35
        self.play(LaggedStart(Indicate(hole_top), Indicate(hole_bot), lag_ratio=0.35), run_time=1.1)
        t5 += 1.1
        self.remove(r_m, d_m, x_m, y_m)
        self.seg_done(5, d, t5, cap5, hole_top, hole_bot)

        # seg 6 — tan graph
        t6 = 0.0
        self.play(FadeOut(axes), FadeOut(ax_l), FadeOut(circ), run_time=0.55)
        t6 += 0.55
        ax2 = Axes(
            x_range=[-1.2, 1.2, PI / 4],
            y_range=[-4, 4, 1],
            x_length=10,
            y_length=4.2,
            axis_config={"include_numbers": False, "font_size": 22},
        ).shift(UP * 0.1)
        ax2_labels = ax2.get_axis_labels(x_label=r"\theta", y_label=r"\tan\theta")
        # tick labels for key angles
        eps = 0.15
        tan_left = ax2.plot(lambda x: np.tan(x), x_range=[-1.45, -PI / 2 - eps], color=BLUE, stroke_width=3)
        tan_mid = ax2.plot(lambda x: np.tan(x), x_range=[-PI / 2 + eps, PI / 2 - eps], color=BLUE, stroke_width=3)
        tan_right = ax2.plot(lambda x: np.tan(x), x_range=[PI / 2 + eps, 1.45], color=BLUE, stroke_width=3)
        v1 = DashedLine(ax2.c2p(PI / 2, -4), ax2.c2p(PI / 2, 4), color=RED, stroke_width=2)
        v2 = DashedLine(ax2.c2p(-PI / 2, -4), ax2.c2p(-PI / 2, 4), color=RED, stroke_width=2)
        cap6 = Text("Between asymptotes the slope sweeps from huge negative to huge positive", font_size=22, color=WHITE)
        cap6.to_edge(DOWN, buff=0.28)
        self.play(Create(ax2), Write(ax2_labels), run_time=1.2)
        t6 += 1.2
        self.play(Create(tan_left), Create(tan_mid), Create(tan_right), Create(v1), Create(v2), run_time=1.4)
        t6 += 1.4
        self.play(Write(cap6), run_time=1.0)
        t6 += 1.0
        self.seg_done(6, d, t6, ax2, ax2_labels, tan_left, tan_mid, tan_right, v1, v2, cap6)

        # seg 7
        t7 = 0.0
        fin = MathTex(r"\tan\theta = \dfrac{\sin\theta}{\cos\theta}", font_size=40, color=GOLD).move_to(UP * 0.35)
        fin2 = Text("Slope of the ray — holes wherever cosine hits zero", font_size=26, color=WHITE)
        fin2.next_to(fin, DOWN, buff=0.48)
        self.play(Write(fin), run_time=1.3)
        t7 += 1.3
        self.play(Write(fin2), run_time=1.1)
        t7 += 1.1
        self.seg_done(7, d, t7, fin, fin2)
