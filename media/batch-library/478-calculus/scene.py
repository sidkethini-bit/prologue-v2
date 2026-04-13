from manim import *


class ProductRuleGeometryScene(Scene):
    D = [6.53, 6.53, 6.58, 6.51, 6.55, 7.13, 7.39, 7.25, 6.22, 6.82]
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
        o = LEFT * 2.2 + DOWN * 0.9
        w, h = 2.8, 1.6
        rect = Rectangle(width=w, height=h, color=BLUE, stroke_width=4).move_to(o + RIGHT * (w / 2) + UP * (h / 2))

        e = 0.0
        title = Text("Product rule from rectangle area", font_size=36, color=GOLD).to_edge(UP, buff=0.28)
        self.play(Write(title), run_time=0.85)
        e += 0.85
        self.seg_done(0, d, e, title)

        e = 0.0
        self.play(Create(rect), run_time=0.85)
        e += 0.85
        labg = MathTex(r"g", font_size=36, color=TEAL).next_to(rect, DOWN, buff=0.2)
        labf = MathTex(r"f", font_size=36, color=YELLOW).next_to(rect, LEFT, buff=0.2)
        self.play(Write(labg), Write(labf), run_time=0.85)
        e += 0.85
        area = MathTex(r"A = f\cdot g", font_size=38, color=WHITE).move_to(UP * 2.35)
        self.play(Write(area), run_time=0.75)
        e += 0.75
        self.seg_done(1, d, e, area)

        e = 0.0
        cap = Text("Perturb both sides by small Δf and Δg", font_size=26, color=WHITE).to_edge(DOWN, buff=0.32)
        self.play(Write(cap), run_time=0.8)
        e += 0.8
        dw, dh = 0.55, 0.35
        big = Rectangle(width=w + dw, height=h + dh, color=GREEN, stroke_width=3, fill_opacity=0.12)
        big.move_to(o + RIGHT * (w + dw) / 2 + UP * (h + dh) / 2)
        self.play(TransformFromCopy(rect, big), run_time=1.0)
        e += 1.0
        self.seg_done(2, d, e, cap, big)

        e = 0.0
        strip_h = Rectangle(width=w, height=dh, color=RED, fill_opacity=0.45, stroke_width=2)
        strip_h.move_to(rect.get_top() + UP * dh / 2 + RIGHT * w / 2 + LEFT * w / 2)
        strip_h.align_to(rect, LEFT)
        self.play(FadeIn(strip_h), run_time=0.7)
        e += 0.7
        t1 = MathTex(r"\approx g\,\Delta f", font_size=32, color=RED).next_to(strip_h, RIGHT, buff=0.25)
        self.play(Write(t1), run_time=0.75)
        e += 0.75
        self.seg_done(3, d, e, strip_h, t1)

        e = 0.0
        strip_v = Rectangle(width=dw, height=h, color=ORANGE, fill_opacity=0.45, stroke_width=2)
        strip_v.move_to(rect.get_right() + RIGHT * dw / 2)
        self.play(FadeIn(strip_v), run_time=0.7)
        e += 0.7
        t2 = MathTex(r"\approx f\,\Delta g", font_size=32, color=ORANGE).next_to(strip_v, UP, buff=0.2)
        self.play(Write(t2), run_time=0.75)
        e += 0.75
        self.seg_done(4, d, e, strip_v, t2)

        e = 0.0
        corner = Rectangle(width=dw, height=dh, color=PURPLE, fill_opacity=0.55, stroke_width=2)
        corner.move_to(rect.get_corner(UR) + RIGHT * dw / 2 + UP * dh / 2)
        self.play(FadeIn(corner), run_time=0.65)
        e += 0.65
        t3 = MathTex(r"\Delta f\,\Delta g", font_size=30, color=PURPLE).next_to(corner, UR, buff=0.1)
        self.play(Write(t3), run_time=0.7)
        e += 0.7
        self.seg_done(5, d, e, corner, t3)

        e = 0.0
        neg = Text("Corner is tiny versus strips when increments are small", font_size=24, color=WHITE).move_to(UP * 2.2)
        self.play(Write(neg), run_time=0.9)
        e += 0.9
        self.play(Indicate(corner, scale_factor=1.1), run_time=0.75)
        e += 0.75
        self.seg_done(6, d, e, neg)

        e = 0.0
        pr = MathTex(r"(fg)' = f'g + fg'", font_size=38, color=GOLD).move_to(DOWN * 2.35)
        self.play(Write(pr), run_time=1.0)
        e += 1.0
        self.seg_done(7, d, e, pr)

        e = 0.0
        geo = Text("Geometry: area change splits into two bars plus negligible patch", font_size=24, color=TEAL).move_to(UP * 2.15)
        self.play(Write(geo), run_time=0.85)
        e += 0.85
        self.seg_done(8, d, e, geo)

        e = 0.0
        fin = Text("Symmetric pair of terms from the two side lengths.", font_size=26, color=WHITE).move_to(ORIGIN)
        self.play(FadeIn(fin), run_time=0.8)
        e += 0.8
        self.play(Indicate(VGroup(labf, labg), scale_factor=1.05), run_time=0.8)
        e += 0.8
        self.seg_done(9, d, e, fin)
        self.wait(0.5)
