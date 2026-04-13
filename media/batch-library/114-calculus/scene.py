from manim import *


class BoxOptimizationScene(Scene):
    D = [6.24, 5.86, 5.40, 6.41, 7.61, 6.12, 5.93, 6.72, 5.81, 6.19]

    def construct(self):
        d = self.D
        sil = 0.55

        L = 4.0
        sheet = Rectangle(width=L, height=L * 0.65, color=WHITE, stroke_width=3).shift(DOWN * 0.35)
        sheet.set_fill(GREY_E, opacity=0.25)

        # seg 0
        t0 = Text("Optimization: open box volume", font_size=38, color=GOLD).to_edge(UP, buff=0.35)
        self.play(Write(t0), run_time=1.0)
        self.wait(max(0.05, d[0] - 1.0 - sil))
        self.play(FadeOut(t0), run_time=sil)

        x_cut = 0.42
        ulc = sheet.get_corner(UL)
        urc = sheet.get_corner(UR)
        dlc = sheet.get_corner(DL)
        drc = sheet.get_corner(DR)
        hs = x_cut
        sq_ul = Square(side_length=hs * 2, color=YELLOW, stroke_width=2, fill_color=YELLOW, fill_opacity=0.45).move_to(ulc + RIGHT * hs + DOWN * hs)
        sq_ur = Square(side_length=hs * 2, color=YELLOW, stroke_width=2, fill_color=YELLOW, fill_opacity=0.45).move_to(urc + LEFT * hs + DOWN * hs)
        sq_dl = Square(side_length=hs * 2, color=YELLOW, stroke_width=2, fill_color=YELLOW, fill_opacity=0.45).move_to(dlc + RIGHT * hs + UP * hs)
        sq_dr = Square(side_length=hs * 2, color=YELLOW, stroke_width=2, fill_color=YELLOW, fill_opacity=0.45).move_to(drc + LEFT * hs + UP * hs)
        corners = VGroup(sq_ul, sq_ur, sq_dl, sq_dr)
        lab_x = MathTex(r"x", font_size=34, color=YELLOW).next_to(sq_ul, LEFT, buff=0.08)

        # seg 1
        cap1 = Text("Cut congruent squares from each corner", font_size=28, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Create(sheet), Write(cap1), run_time=1.4)
        self.wait(max(0.05, d[1] - 1.4 - sil))
        self.play(FadeOut(cap1), run_time=sil)

        # seg 2
        cap2 = Text("Fold sides up to make an open box", font_size=28, color=BLUE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap2), FadeIn(corners), Write(lab_x), run_time=1.6)
        fold1 = DashedLine(sheet.get_left() + UP * 0.4, sheet.get_right() + UP * 0.4, color=GRAY)
        fold2 = DashedLine(sheet.get_left() + DOWN * 0.4, sheet.get_right() + DOWN * 0.4, color=GRAY)
        self.play(Create(fold1), Create(fold2), run_time=1.0)
        self.wait(max(0.05, d[2] - 2.6 - sil))
        self.play(FadeOut(cap2), run_time=sil)

        # seg 3
        cap3 = Text("Height x, square base side L minus two x", font_size=26, color=GREEN).to_edge(DOWN, buff=0.28)
        dim = MathTex(r"\text{base} = L - 2x,\quad \text{height} = x", font_size=32, color=GREEN).move_to(UP * 2.35)
        self.play(Write(cap3), Write(dim), run_time=1.6)
        self.wait(max(0.05, d[3] - 1.6 - sil))
        self.play(FadeOut(cap3), run_time=sil)

        # seg 4 volume formula
        cap4 = Text("Volume is x times base squared", font_size=28, color=TEAL).to_edge(DOWN, buff=0.3)
        vol = MathTex(r"V(x) = x(L-2x)^2", font_size=40, color=TEAL).move_to(UP * 2.35)
        self.play(Write(cap4), ReplacementTransform(dim, vol), run_time=1.5)
        self.wait(max(0.05, d[4] - 1.5 - sil))
        self.play(FadeOut(cap4), run_time=sil)

        # seg 5 differentiate
        cap5 = Text("Differentiate V with respect to x", font_size=28, color=YELLOW).to_edge(DOWN, buff=0.3)
        self.play(Write(cap5), run_time=1.0)
        self.wait(max(0.05, d[5] - 1.0 - sil))
        self.play(FadeOut(cap5), run_time=sil)

        # seg 6 critical
        cap6 = Text("Set derivative zero inside the feasible cut range", font_size=24, color=GOLD).to_edge(DOWN, buff=0.25)
        crit = MathTex(r"V'(x) = 0", font_size=40, color=GOLD).move_to(UP * 2.35)
        self.play(Write(cap6), Write(crit), run_time=1.4)
        self.wait(max(0.05, d[6] - 1.4 - sil))
        self.play(FadeOut(cap6), run_time=sil)

        # seg 7 endpoints
        cap7 = Text("Compare with x equals zero or the fold collision limit", font_size=24, color=ORANGE).to_edge(DOWN, buff=0.25)
        self.play(Write(cap7), run_time=1.3)
        self.wait(max(0.05, d[7] - 1.3 - sil))
        self.play(FadeOut(cap7), run_time=sil)

        # seg 8 maximum between
        cap8 = Text("Maximum volume usually lies strictly inside", font_size=26, color=GREEN).to_edge(DOWN, buff=0.28)
        self.play(Write(cap8), run_time=1.1)
        self.wait(max(0.05, d[8] - 1.1 - sil))
        self.play(FadeOut(cap8), run_time=sil)

        # seg 9
        fin = Text("Sketch V of x to see the balance of height and base", font_size=26, color=GOLD).move_to(DOWN * 2.2)
        self.play(Write(fin), run_time=1.3)
        self.wait(max(0.05, d[9] - 1.3 - 1.0 - 0.5))
        self.play(
            FadeOut(fin),
            FadeOut(vol),
            FadeOut(crit),
            FadeOut(sheet),
            FadeOut(corners),
            FadeOut(lab_x),
            FadeOut(fold1),
            FadeOut(fold2),
            run_time=1.0,
        )
        self.wait(0.5)
