from manim import *


class GenScene35(Scene):
    def construct(self):
        D = [5.61, 6.45, 5.47, 5.8, 8.56, 6.69, 5.73, 6.09] * 8
        i = 0
        title = Text("Midpoint Formula in the Coordinate Plane", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.55
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        ax = Axes(x_range=[0, 8, 1], y_range=[0, 7, 1], x_length=5.6, y_length=4.0).shift(UP * 0.15)
        xl = MathTex("x", font_size=22).next_to(ax.x_axis.get_end(), DOWN, 0.12)
        yl = MathTex("y", font_size=22).next_to(ax.y_axis.get_end(), LEFT, 0.12)
        cap = Text("Plot A(2, 1) and B(6, 5) in the first quadrant", font_size=22).to_edge(DOWN, buff=0.38)
        main = VGroup(ax, xl, yl, cap)
        rt = 1.0
        self.play(Create(ax), Write(xl), Write(yl), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        pa, pb = ax.c2p(2, 1), ax.c2p(6, 5)
        da, db = Dot(pa, color=YELLOW), Dot(pb, color=YELLOW)
        lab = VGroup(MathTex("A(2,1)", font_size=22).next_to(pa, DL, 0.1), MathTex("B(6,5)", font_size=22).next_to(pb, UR, 0.1))
        cap2 = Text("Endpoints read from the grid", font_size=22).to_edge(DOWN, buff=0.38)
        main2 = VGroup(main, da, db, lab, cap2)
        rt = 0.35
        self.play(FadeOut(cap), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(FadeIn(da), FadeIn(db), Write(lab), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        seg = Line(pa, pb, color=BLUE, stroke_width=4)
        pm = ax.c2p(4, 3)
        dm = Dot(pm, color=RED)
        mlab = MathTex("M(4,3)", font_size=22, color=RED).next_to(pm, RIGHT, 0.12)
        cap3 = Text("Midpoint lies halfway along segment AB", font_size=22).to_edge(DOWN, buff=0.38)
        main3 = VGroup(main2, seg, dm, mlab, cap3)
        rt = 0.35
        self.play(FadeOut(cap2), run_time=rt)
        r0 = rt
        rt = 1.1
        self.play(Create(seg), FadeIn(dm), Write(mlab), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        st = MathTex(r"M=\left(\tfrac{2+6}{2},\tfrac{1+5}{2}\right)=(4,3)", font_size=24).next_to(ax, DOWN, buff=0.62)
        cap4 = Text("Average the coordinates—formula sits below the axes", font_size=22).to_edge(DOWN, buff=0.22)
        main4 = VGroup(main3, st, cap4)
        rt = 0.35
        self.play(FadeOut(cap3), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(Write(st), FadeIn(cap4), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        fm = MathTex(r"M=\left(\frac{x_1+x_2}{2},\frac{y_1+y_2}{2}\right)", font_size=24).next_to(st, DOWN, buff=0.22)
        cap5 = Text("General midpoint formula, kept clear of axis ticks", font_size=22).to_edge(DOWN, buff=0.18)
        main5 = VGroup(main4, fm, cap5)
        rt = 0.35
        self.play(FadeOut(cap4), run_time=rt)
        r0 = rt
        rt = 1.0
        self.play(Write(fm), FadeIn(cap5), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        recap = Text("From A(2,1) and B(6,5) the midpoint is (4,3)", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(VGroup(ax, xl, yl, da, db, lab, seg, dm, mlab, st, fm, cap5)), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(recap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, recap)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "The midpoint averages coordinates: M = ((x₁+x₂)/2, (y₁+y₂)/2);\nfor (2,1) and (6,5) you get (4,3).",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.05
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
