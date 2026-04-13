from manim import *
import numpy as np


class ProductRuleAreaScene(Scene):
    D = [6.19, 6.15, 6.03, 7.27, 6.24, 5.43, 7.03, 5.21, 7.56, 5.16]

    def construct(self):
        d = self.D
        sil = 0.55

        # seg 0
        t0 = Text("Product rule from area", font_size=42, color=GOLD).to_edge(UP, buff=0.35)
        m0 = MathTex(r"\text{Let } h = u\,v", font_size=38, color=WHITE).next_to(t0, DOWN, buff=0.3)
        self.play(Write(t0), run_time=0.9)
        self.play(Write(m0), run_time=1.0)
        self.wait(max(0.05, d[0] - 1.9 - sil))
        self.play(FadeOut(t0), FadeOut(m0), run_time=sil)

        def rect_at(u, v):
            r = Rectangle(width=u, height=v, color=BLUE, fill_color=BLUE, fill_opacity=0.35, stroke_width=3)
            r.move_to(ORIGIN)
            return r

        u0, v0 = 3.0, 2.0
        base = rect_at(u0, v0)
        lu = MathTex(r"u", font_size=36, color=YELLOW).next_to(base, DOWN, buff=0.2)
        lv = MathTex(r"v", font_size=36, color=YELLOW).next_to(base, RIGHT, buff=0.2)

        # seg 1
        cap1 = Text("Area equals u times v", font_size=30, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Create(base), Write(lu), Write(lv), Write(cap1), run_time=1.8)
        self.wait(max(0.05, d[1] - 1.8 - sil))
        self.play(FadeOut(cap1), run_time=sil)

        # seg 2 both change
        cap2 = Text("Both sides wiggle as x changes", font_size=28, color=WHITE).to_edge(DOWN, buff=0.3)
        r1 = rect_at(3.35, 2.25)
        self.play(Write(cap2), run_time=0.9)
        self.play(
            Transform(base, r1),
            lu.animate.shift(RIGHT * 0.12 + UP * 0.06),
            lv.animate.shift(UP * 0.1 + LEFT * 0.06),
            run_time=1.2,
        )
        self.wait(max(0.05, d[2] - 2.1 - sil))
        self.play(FadeOut(cap2), run_time=sil)

        # seg 3 strips
        cap3 = Text("Two thin strips: u times d v and v times d u", font_size=24, color=TEAL).to_edge(DOWN, buff=0.25)
        du_strip = Rectangle(width=0.35, height=2.25, color=GREEN, fill_color=GREEN, fill_opacity=0.5, stroke_width=2).align_to(base, RIGHT).shift(LEFT * 0.18)
        dv_strip = Rectangle(width=3.35, height=0.28, color=ORANGE, fill_color=ORANGE, fill_opacity=0.5, stroke_width=2).align_to(base, UP).shift(DOWN * 0.14)
        self.play(Write(cap3), FadeIn(du_strip), FadeIn(dv_strip), run_time=1.5)
        self.wait(max(0.05, d[3] - 1.5 - sil))
        self.play(FadeOut(cap3), FadeOut(du_strip), FadeOut(dv_strip), run_time=sil)

        # seg 4 sum areas
        cap4 = Text("Leading change: u d v plus v d u", font_size=28, color=GOLD).to_edge(DOWN, buff=0.3)
        approx = MathTex(r"\Delta(uv) \approx u\,\Delta v + v\,\Delta u", font_size=34, color=GOLD).move_to(UP * 2.3)
        self.play(Write(cap4), Write(approx), run_time=1.6)
        self.wait(max(0.05, d[4] - 1.6 - sil))
        self.play(FadeOut(cap4), FadeOut(approx), run_time=sil)

        # seg 5 formula
        cap5 = MathTex(r"(uv)' = u'v + uv'", font_size=42, color=GREEN).move_to(UP * 2.25)
        self.play(Write(cap5), run_time=1.2)
        self.wait(max(0.05, d[5] - 1.2 - sil))
        self.play(FadeOut(cap5), run_time=sil)

        # seg 6 cross terms
        cap6 = Text("Not just u prime times v prime", font_size=30, color=RED).to_edge(DOWN, buff=0.3)
        cross = MathTex(r"\neq u'v'", font_size=40, color=RED).next_to(base, UP, buff=0.5)
        self.play(Write(cap6), Write(cross), run_time=1.2)
        self.wait(max(0.05, d[6] - 1.2 - sil))
        self.play(FadeOut(cap6), FadeOut(cross), run_time=sil)

        # seg 7 one fixed
        cap7 = Text("Each term freezes one factor", font_size=28, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap7), Indicate(lu, scale_factor=1.15), run_time=1.0)
        self.play(Indicate(lv, scale_factor=1.15), run_time=1.0)
        self.wait(max(0.05, d[7] - 2.0 - sil))
        self.play(FadeOut(cap7), run_time=sil)

        # seg 8 algebra link
        cap8 = Text("Matches expanding u plus d u times v plus d v", font_size=24, color=TEAL).to_edge(DOWN, buff=0.25)
        self.play(Write(cap8), run_time=1.2)
        self.wait(max(0.05, d[8] - 1.2 - sil))
        self.play(FadeOut(cap8), run_time=sil)

        # seg 9
        fin = Text("Draw the rectangle whenever you see a product", font_size=28, color=GOLD).move_to(UP * 2.45)
        self.play(Write(fin), run_time=1.1)
        self.wait(max(0.05, d[9] - 1.1 - 1.0 - 0.5))
        self.play(FadeOut(fin), FadeOut(base), FadeOut(lu), FadeOut(lv), run_time=1.0)
        self.wait(0.5)
