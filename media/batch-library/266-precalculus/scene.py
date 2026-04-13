from manim import *
import numpy as np


class EllipseHyperbolaFocusScene(Scene):
    D = [7.008, 5.544, 7.248, 7.296, 7.344, 7.296, 7.320, 8.064, 7.920, 7.608]

    def construct(self):
        d = self.D
        title = Text("Ellipse & hyperbola: focal distances", font_size=34, color=BLUE)
        self.play(Write(title), run_time=0.8)
        self.wait(d[0] - 0.8)
        self.wait(0.65)

        self.play(title.animate.scale(0.5).to_edge(UP), run_time=0.5)
        c = 1.15
        fL = np.array([-c, 0, 0])
        fR = np.array([c, 0, 0])
        d1 = Dot(fL, radius=0.09, color=RED)
        d2 = Dot(fR, radius=0.09, color=RED)
        fl = MathTex(r"F_1", font_size=32, color=RED).next_to(d1, DOWN, buff=0.12)
        fr = MathTex(r"F_2", font_size=32, color=RED).next_to(d2, DOWN, buff=0.12)
        self.play(FadeIn(d1), FadeIn(d2), Write(fl), Write(fr), run_time=0.8)
        self.wait(d[1] - 0.5 - 0.8)
        self.wait(0.65)

        a_el = 1.85
        b_el = np.sqrt(max(0.01, a_el ** 2 - c ** 2))

        def ell_pt(t):
            return np.array([a_el * np.cos(t), b_el * np.sin(t), 0])

        P = Dot(ell_pt(0.9), radius=0.08, color=YELLOW)
        ln1 = Line(fL, P.get_center(), color=GREEN, stroke_width=3)
        ln2 = Line(fR, P.get_center(), color=GREEN, stroke_width=3)
        self.play(FadeIn(P), Create(ln1), Create(ln2), run_time=0.8)
        self.wait(d[2] - 0.8)
        self.wait(0.65)

        ell = ParametricFunction(ell_pt, t_range=[0, TAU], color=BLUE, stroke_width=3)
        self.play(Create(ell), run_time=1.2)
        std = MathTex(r"\frac{x^2}{a^2}+\frac{y^2}{b^2}=1", font_size=32).to_edge(DOWN, buff=0.2)
        self.play(Write(std), run_time=0.7)
        self.wait(d[3] - 1.2 - 0.7)
        self.wait(0.65)

        self.play(FadeOut(std), run_time=0.5)
        hyp_def = Text("Hyperbola: |PF1 − PF2| stays constant", font_size=28, color=ORANGE).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(hyp_def), run_time=0.7)
        self.wait(d[4] - 0.5 - 0.7)
        self.wait(0.65)

        self.play(FadeOut(hyp_def), FadeOut(ln1), FadeOut(ln2), FadeOut(P), FadeOut(ell), run_time=0.6)
        a_h = 0.95
        b_h = np.sqrt(max(0.01, c ** 2 - a_h ** 2))

        def hyp_r(t):
            return np.array([a_h * np.cosh(t), b_h * np.sinh(t), 0])

        def hyp_l(t):
            return np.array([-a_h * np.cosh(t), b_h * np.sinh(t), 0])

        hr = ParametricFunction(hyp_r, t_range=[-1.15, 1.15], color=PURPLE, stroke_width=3)
        hl = ParametricFunction(hyp_l, t_range=[-1.15, 1.15], color=PURPLE, stroke_width=3)
        self.play(Create(hr), run_time=0.9)
        self.play(Create(hl), run_time=0.9)
        self.wait(d[5] - 0.6 - 0.9 - 0.9)
        self.wait(0.65)

        branch = Text("Two branches, one pair of foci", font_size=28).next_to(title, DOWN, buff=0.1)
        self.play(FadeIn(branch), run_time=0.6)
        self.wait(d[6] - 0.6)
        self.wait(0.65)

        self.play(FadeOut(branch), run_time=0.5)
        alg = MathTex(r"\frac{x^2}{a^2}-\frac{y^2}{b^2}=1", font_size=34, color=GOLD).to_edge(DOWN, buff=0.2)
        self.play(Write(alg), run_time=0.8)
        self.wait(d[7] - 0.5 - 0.8)
        self.wait(0.65)

        self.play(FadeOut(alg), run_time=0.5)
        apps = Text("Ellipses: closed orbits; hyperbolas: open, fast growth", font_size=26).to_edge(DOWN, buff=0.18)
        self.play(FadeIn(apps), run_time=0.7)
        self.wait(d[8] - 0.5 - 0.7)
        self.wait(0.65)

        self.play(FadeOut(apps), run_time=0.5)
        recap = Text("Ellipse: constant sum. Hyperbola: constant |difference|.", font_size=28, color=TEAL).to_edge(
            DOWN, buff=0.2
        )
        self.play(FadeIn(recap), run_time=0.7)
        self.wait(d[9] - 0.5 - 0.7)

        self.play(
            FadeOut(title),
            FadeOut(d1),
            FadeOut(d2),
            FadeOut(fl),
            FadeOut(fr),
            FadeOut(hr),
            FadeOut(hl),
            FadeOut(recap),
            run_time=0.5,
        )
        self.wait(0.5)
