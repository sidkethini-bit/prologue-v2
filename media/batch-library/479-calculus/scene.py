from manim import *


class RelatedRatesShadowScene(Scene):
    D = [6.39, 5.81, 6.22, 7.27, 7.23, 6.75, 7.27, 7.08, 5.55, 6.02]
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
        base = DOWN * 1.2
        lamp_foot = LEFT * 2.8 + base
        lamp_top = lamp_foot + UP * 3.0
        post = Line(lamp_foot, lamp_top, color=YELLOW, stroke_width=6)
        ground = Line(LEFT * 4.5 + base, RIGHT * 4.5 + base, color=GRAY, stroke_width=3)

        e = 0.0
        title = Text("Related rates: lamp post shadow", font_size=34, color=GOLD).to_edge(UP, buff=0.28)
        self.play(Write(title), run_time=0.85)
        e += 0.85
        self.seg_done(0, d, e, title)

        e = 0.0
        self.play(Create(ground), Create(post), run_time=1.0)
        e += 1.0
        cap = Text("Tall lamp, walker on level ground", font_size=26, color=WHITE).to_edge(DOWN, buff=0.32)
        self.play(Write(cap), run_time=0.75)
        e += 0.75
        self.seg_done(1, d, e, cap)

        e = 0.0
        x0 = 0.9
        pf = lamp_foot + RIGHT * x0 * 3.2
        ptop = pf + UP * 1.15
        person_b = Line(pf, ptop, color=BLUE, stroke_width=5)
        bulb = Dot(lamp_top, radius=0.1, color=WHITE)
        self.play(FadeIn(bulb), Create(person_b), run_time=0.9)
        e += 0.9
        ray = DashedLine(lamp_top, pf + RIGHT * 3.8 + base, color=ORANGE, stroke_width=2)
        self.play(Create(ray), run_time=0.75)
        e += 0.75
        self.seg_done(2, d, e)

        e = 0.0
        tip = ray.get_end()
        sh = Line(pf, tip, color=RED, stroke_width=4)
        self.play(Create(sh), run_time=0.65)
        e += 0.65
        cap2 = Text("Light ray through the head defines shadow tip", font_size=24, color=WHITE).move_to(UP * 2.25)
        self.play(Write(cap2), run_time=0.85)
        e += 0.85
        self.seg_done(3, d, e, cap2)

        e = 0.0
        tri_big = Polygon(lamp_foot, lamp_top, tip, color=GREEN, fill_opacity=0.15, stroke_width=2)
        tri_small = Polygon(pf, ptop, tip, color=TEAL, fill_opacity=0.22, stroke_width=2)
        self.play(FadeIn(tri_big), FadeIn(tri_small), run_time=0.9)
        e += 0.9
        cap3 = Text("Nested similar triangles link heights and distances", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.3)
        self.play(Write(cap3), run_time=0.85)
        e += 0.85
        self.seg_done(4, d, e, cap3)

        e = 0.0
        self.play(person_b.animate.shift(RIGHT * 0.45), run_time=0.85)
        e += 0.85
        new_ray = DashedLine(lamp_top, lamp_foot + RIGHT * 5.2 + base, color=ORANGE, stroke_width=2)
        self.play(Transform(ray, new_ray), run_time=0.75)
        e += 0.75
        cap4 = Text("Walking away reshapes the triangle and lengthens shadow", font_size=22, color=WHITE).move_to(UP * 2.15)
        self.play(Write(cap4), run_time=0.85)
        e += 0.85
        self.seg_done(5, d, e, cap4)

        e = 0.0
        eq = MathTex(r"\text{differentiate the ratio relation with respect to } t", font_size=28, color=GOLD).move_to(DOWN * 2.35)
        self.play(Write(eq), run_time=0.95)
        e += 0.95
        self.seg_done(6, d, e, eq)

        e = 0.0
        imp = Text("All lengths are implicit functions of time", font_size=26, color=TEAL).move_to(UP * 2.2)
        self.play(Write(imp), run_time=0.8)
        e += 0.8
        self.seg_done(7, d, e, imp)

        e = 0.0
        sub = Text("Plug known rates at an instant to solve for the unknown rate", font_size=24, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(sub), run_time=0.85)
        e += 0.85
        self.seg_done(8, d, e, sub)

        e = 0.0
        fin = Text("Same geometry: proportional triangles drive related rates.", font_size=26, color=GOLD).move_to(ORIGIN + UP * 0.05)
        self.play(FadeIn(fin), run_time=0.85)
        e += 0.85
        self.play(Indicate(VGroup(tri_big, tri_small), scale_factor=1.03), run_time=0.85)
        e += 0.85
        self.seg_done(9, d, e, fin)
        self.wait(0.5)
