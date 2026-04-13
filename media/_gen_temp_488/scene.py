from manim import *


class BayesMedicalTestScene(Scene):
    D = [6.240, 6.144, 6.480, 6.600, 6.888, 7.296, 6.384, 7.224, 6.336, 7.608]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        sick_w, well_w = 1.6, 5.6
        h = 3.0
        sick_rect = Rectangle(width=sick_w, height=h, color=RED, fill_opacity=0.45, stroke_width=3).shift(LEFT * 2.45)
        well_rect = Rectangle(width=well_w, height=h, color=GRAY, fill_opacity=0.35, stroke_width=3).shift(RIGHT * 1.35)

        tp_h = h * 0.9
        fn_h = h * 0.1
        tp = Rectangle(width=sick_w * 0.92, height=tp_h, color=ORANGE, fill_opacity=0.75, stroke_width=2).move_to(
            sick_rect.get_center() + UP * (fn_h / 2)
        )
        fn = Rectangle(width=sick_w * 0.92, height=fn_h, color=DARK_BROWN, fill_opacity=0.6, stroke_width=2).move_to(
            sick_rect.get_center() - UP * (tp_h / 2)
        )

        fp_h = h * 0.05
        tn_h = h * 0.95
        fp = Rectangle(width=well_w * 0.94, height=fp_h, color=ORANGE, fill_opacity=0.65, stroke_width=2).move_to(
            well_rect.get_center() + UP * (tn_h / 2)
        )
        tn = Rectangle(width=well_w * 0.94, height=tn_h, color=GREEN, fill_opacity=0.35, stroke_width=2).move_to(
            well_rect.get_center() - UP * (fp_h / 2)
        )

        e = 0.0
        title = Text("Bayes: medical test with a rare disease", font_size=28, color=GOLD).to_edge(UP, buff=0.15)
        self.play(Write(title), run_time=0.6)
        e += 0.6
        self.wseg(0, e)

        e = 0.0
        self.play(FadeIn(sick_rect), FadeIn(well_rect), run_time=0.75)
        e += 0.75
        ls = Text("Small sick slice vs large healthy slice", font_size=24, color=WHITE).to_edge(DOWN, buff=0.2)
        self.play(Write(ls), run_time=0.55)
        e += 0.55
        self.wseg(1, e)

        e = 0.0
        n1 = Text("Healthy people can still test positive", font_size=24, color=YELLOW).move_to(ls)
        self.play(Transform(ls, n1), run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        self.play(FadeIn(tp), FadeIn(fn), FadeIn(fp), FadeIn(tn), run_time=0.85)
        e += 0.85
        self.wseg(3, e)

        e = 0.0
        leg = Text("Orange: positive test (true + false)", font_size=24, color=ORANGE).move_to(ls)
        self.play(Transform(ls, leg), run_time=0.55)
        e += 0.55
        self.play(Indicate(VGroup(tp, fp), scale_factor=1.04), run_time=0.65)
        e += 0.65
        self.wseg(4, e)

        e = 0.0
        form = MathTex(r"P(\text{sick}\mid+) \approx \frac{\text{true +}}{\text{all +}}", font_size=28).to_edge(DOWN, buff=0.35)
        self.play(Write(form), run_time=0.75)
        e += 0.75
        self.wseg(5, e)

        e = 0.0
        self.play(Indicate(tp, scale_factor=1.06), Indicate(fp, scale_factor=1.06), run_time=0.75)
        e += 0.75
        self.wseg(6, e)

        e = 0.0
        n2 = Text("Rare disease → many positives are false alarms", font_size=24, color=WHITE).to_edge(DOWN, buff=0.15)
        self.play(FadeOut(form), FadeIn(n2), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        n3 = Text("Posterior combines base rate, sensitivity, specificity", font_size=24, color=TEAL).move_to(n2)
        self.play(Transform(n2, n3), run_time=0.65)
        e += 0.65
        self.play(Indicate(sick_rect, scale_factor=1.03), run_time=0.65)
        e += 0.65
        self.wseg(8, e)

        e = 0.0
        fin = Text("Areas make the Bayes update tangible", font_size=26, color=GOLD).move_to(n2)
        self.play(Transform(n2, fin), run_time=0.55)
        e += 0.55
        self.play(Indicate(VGroup(tp, fp), scale_factor=1.03), run_time=0.55)
        e += 0.55
        self.wseg(9, e)
        self.wait(0.5)
