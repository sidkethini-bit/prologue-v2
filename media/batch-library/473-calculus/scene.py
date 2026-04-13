from manim import *
import numpy as np


class ChainRuleGearsScene(Scene):
    D = [6.15, 5.04, 6.31, 6.91, 7.56, 8.74, 6.31, 6.82, 7.23, 6.00]
    SIL = {str(i): 0.65 for i in range(9)}

    def seg_done(self, i, d, elapsed, *to_fade):
        sil = self.SIL.get(str(i))
        fade_rt = 0.55 if sil is None else 0.65
        if sil is None:
            if to_fade:
                self.wait(max(0.0, d[i] - elapsed - fade_rt))
                self.play(FadeOut(VGroup(*to_fade)), run_time=fade_rt)
            else:
                self.wait(max(0.0, d[i] - elapsed))
        else:
            self.wait(max(0.0, d[i] - elapsed - fade_rt))
            if to_fade:
                self.play(FadeOut(VGroup(*to_fade)), run_time=fade_rt)
            else:
                self.wait(fade_rt)

    def construct(self):
        d = self.D
        g1 = Circle(radius=0.85, color=BLUE, stroke_width=4).shift(LEFT * 2.1)
        g2 = Circle(radius=0.55, color=RED, stroke_width=4).shift(RIGHT * 1.35)
        teeth = VGroup()
        for k in range(8):
            ang = k * PI / 4 + 0.2
            teeth.add(Dot(g1.get_center() + 0.78 * np.array([np.cos(ang), np.sin(ang), 0]), radius=0.045, color=WHITE))
            teeth.add(Dot(g2.get_center() + 0.48 * np.array([np.cos(ang + 0.4), np.sin(ang + 0.4), 0]), radius=0.045, color=WHITE))

        e = 0.0
        title = Text("Chain rule as chained gears", font_size=38, color=GOLD).to_edge(UP, buff=0.3)
        self.play(Write(title), run_time=0.85)
        e += 0.85
        self.seg_done(0, d, e, title)

        e = 0.0
        mesh = Text("Gear A drives gear B at the contact teeth", font_size=26, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Create(g1), Create(g2), Write(mesh), run_time=1.1)
        e += 1.1
        self.seg_done(1, d, e, mesh)

        e = 0.0
        self.play(FadeIn(teeth), run_time=0.9)
        e += 0.9
        cap = Text("Teeth enforce a fixed turn ratio", font_size=26, color=YELLOW).move_to(UP * 2.4)
        self.play(Write(cap), run_time=0.85)
        e += 0.85
        self.seg_done(2, d, e, cap)

        e = 0.0
        ar1 = Arrow(g1.get_center() + UP * 0.55, g1.get_center() + LEFT * 0.75 + UP * 0.25, buff=0, color=BLUE, stroke_width=4, max_tip_length_to_length_ratio=0.25)
        laba = Text("rate A", font_size=24, color=BLUE).next_to(ar1, UL, buff=0.05)
        self.play(Create(ar1), FadeIn(laba), run_time=0.85)
        e += 0.85
        self.seg_done(3, d, e, ar1, laba)

        e = 0.0
        ar2 = Arrow(g2.get_center() + DOWN * 0.35, g2.get_center() + RIGHT * 0.65 + DOWN * 0.15, buff=0, color=RED, stroke_width=4, max_tip_length_to_length_ratio=0.25)
        labb = Text("rate B", font_size=24, color=RED).next_to(ar2, DR, buff=0.05)
        self.play(Create(ar2), FadeIn(labb), run_time=0.85)
        e += 0.85
        ratio = MathTex(r"\text{ratio } R", font_size=32, color=GREEN).move_to(DOWN * 2.15)
        self.play(Write(ratio), run_time=0.75)
        e += 0.75
        self.seg_done(4, d, e, ar2, labb, ratio)

        e = 0.0
        prod = MathTex(r"\text{output rate} \approx R \times (\text{input rate})", font_size=30, color=WHITE).move_to(UP * 2.25)
        self.play(Write(prod), run_time=1.0)
        e += 1.0
        self.play(Rotate(g1, PI / 5, about_point=g1.get_center()), Rotate(g2, -PI * 0.85 / 5, about_point=g2.get_center()), run_time=1.0)
        e += 1.0
        self.seg_done(5, d, e, prod)

        e = 0.0
        chain = MathTex(r"\frac{dy}{dx} = \frac{dy}{du}\cdot\frac{du}{dx}", font_size=36, color=GOLD).move_to(DOWN * 2.0)
        self.play(Write(chain), run_time=1.1)
        e += 1.1
        mid = Text("u is the interface variable", font_size=26, color=TEAL).to_edge(DOWN, buff=0.35)
        self.play(Write(mid), run_time=0.8)
        e += 0.8
        self.seg_done(6, d, e, chain, mid)

        e = 0.0
        note = Text("Neither factor alone gives the full change; multiply the layers", font_size=24, color=WHITE).move_to(UP * 2.3)
        self.play(Write(note), run_time=0.95)
        e += 0.95
        self.play(Indicate(VGroup(g1, g2), scale_factor=1.04), run_time=0.85)
        e += 0.85
        self.seg_done(7, d, e, note)

        e = 0.0
        fin = Text("Nested functions → multiply derivatives", font_size=28, color=GOLD).move_to(ORIGIN + DOWN * 0.1)
        self.play(Write(fin), run_time=0.9)
        e += 0.9
        self.seg_done(8, d, e, fin)

        e = 0.0
        last = Text("Same picture as compounding two conversion factors.", font_size=26, color=WHITE).move_to(ORIGIN)
        self.play(FadeIn(last), run_time=0.85)
        e += 0.85
        self.play(Indicate(last, scale_factor=1.02), run_time=0.75)
        e += 0.75
        self.seg_done(9, d, e, last)
        self.wait(0.5)
