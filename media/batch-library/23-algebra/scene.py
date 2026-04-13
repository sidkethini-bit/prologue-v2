from manim import *
import numpy as np


class LogarithmsUndoExpScene(Scene):
    D = [5.232, 7.68, 5.856, 5.88, 6.672, 5.904, 5.568]

    def construct(self):
        d = self.D

        # seg 0
        title = Text("Logarithms undo exponentials", font_size=40, color=GOLD).to_edge(UP, buff=0.35)
        q = Text("What exponent takes the base\nto this number?", font_size=28, color=WHITE, line_spacing=1.1)
        q.move_to(ORIGIN)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(q, shift=UP * 0.2), run_time=1.3)
        self.wait(d[0] - 2.5)
        self.play(FadeOut(title), FadeOut(q), run_time=0.55)

        # seg 1 — 2^3 = 8 ↔ log_2(8)=3
        exp_b = RoundedRectangle(width=3.2, height=1.1, corner_radius=0.15, color=BLUE, stroke_width=3)
        exp_b.move_to(UP * 0.9)
        exp_l = Text("2³ = 8", font_size=36, color=BLUE).move_to(exp_b.get_center())
        log_b = RoundedRectangle(width=3.4, height=1.1, corner_radius=0.15, color=RED, stroke_width=3)
        log_b.move_to(DOWN * 0.9)
        log_l = MathTex(r"\log_2(8) = 3", font_size=36, color=RED).move_to(log_b.get_center())
        arr = MathTex(r"\Leftrightarrow", font_size=40, color=YELLOW).move_to(ORIGIN)
        self.play(Create(exp_b), Write(exp_l), run_time=1.6)
        self.play(Write(arr), run_time=1.0)
        self.play(Create(log_b), Write(log_l), run_time=1.6)
        self.wait(d[1] - 4.2)
        self.play(FadeOut(exp_b), FadeOut(exp_l), FadeOut(log_b), FadeOut(log_l), FadeOut(arr), run_time=0.55)

        # seg 2 — definition
        defn = MathTex(r"\log_b(x) = y", r"\;\Leftrightarrow\;", r"b^{y} = x", font_size=38)
        defn[0].set_color(RED)
        defn[2].set_color(BLUE)
        defn.move_to(UP * 0.4)
        cap = Text("Read the log as: the exponent on b that gives x.", font_size=26, color=GREY_A)
        cap.to_edge(DOWN, buff=0.4)
        self.play(Write(defn), run_time=2.2)
        self.play(FadeIn(cap, shift=UP * 0.15), run_time=1.0)
        self.wait(d[2] - 3.2)
        self.play(FadeOut(defn), FadeOut(cap), run_time=0.55)

        # seg 3 — inverses
        inv = MathTex(r"f(x)=b^{x}", r"\quad\text{and}\quad", r"g(x)=\log_b(x)")
        inv[0].set_color(BLUE)
        inv[2].set_color(RED)
        inv.scale(0.95).move_to(UP * 0.3)
        note = Text("They undo each other (for valid inputs).", font_size=28, color=WHITE)
        note.next_to(inv, DOWN, buff=0.6)
        self.play(Write(inv), run_time=1.8)
        self.play(Write(note), run_time=0.7)
        self.wait(d[3] - 2.5)
        self.play(FadeOut(inv), FadeOut(note), run_time=0.55)

        # seg 4 — fast vs slow
        ax = Axes(
            x_range=[0, 4, 1],
            y_range=[0, 18, 4],
            x_length=6,
            y_length=3.2,
            axis_config={"include_numbers": True, "font_size": 22},
        ).move_to(UP * 0.1)
        ecurve = ax.plot(lambda x: min(2**x, 17), x_range=[0, 3.9], color=BLUE, stroke_width=3)
        lcurve = ax.plot(
            lambda x: 2.2 * np.log(max(x, 0.08)) / np.log(2),
            x_range=[0.35, 4],
            color=RED,
            stroke_width=3,
        )
        t_exp = Text("2^x shoots up", font_size=24, color=BLUE).next_to(ax, UP, buff=0.15)
        t_log = Text("log grows slowly", font_size=24, color=RED).to_edge(DOWN, buff=0.35)
        self.play(Create(ax), run_time=1.4)
        self.play(Create(ecurve), Write(t_exp), run_time=1.2)
        self.play(Create(lcurve), Write(t_log), run_time=1.2)
        self.wait(d[4] - 3.8)
        self.play(FadeOut(ax), FadeOut(ecurve), FadeOut(lcurve), FadeOut(t_exp), FadeOut(t_log), run_time=0.55)

        # seg 5 — ln and log10
        ln_tex = MathTex(r"\ln(x) = \log_e(x)", r"\quad\text{undoes}\quad", r"e^x", font_size=34)
        ln_tex[0].set_color(GREEN)
        ln_tex[2].set_color(GREEN)
        ln_tex.move_to(UP * 0.5)
        lg_tex = MathTex(r"\log_{10}(x)", r"\quad\text{undoes}\quad", r"10^x", font_size=34)
        lg_tex[0].set_color(ORANGE)
        lg_tex[2].set_color(ORANGE)
        lg_tex.move_to(DOWN * 0.5)
        self.play(Write(ln_tex), run_time=1.5)
        self.play(Write(lg_tex), run_time=1.3)
        self.wait(d[5] - 2.8)
        self.play(FadeOut(ln_tex), FadeOut(lg_tex), run_time=0.6)

        # seg 6
        end = Text("The log counts how many times you scale by the base to reach x.", font_size=28, color=GOLD)
        end.move_to(ORIGIN)
        self.play(Write(end), run_time=2.5)
        self.wait(d[6] - 2.5)
