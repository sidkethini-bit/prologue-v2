from manim import *


class GenScene95(Scene):
    def construct(self):
        D = [8.01, 7.36, 6.57, 7.08, 7.94, 6.64, 7.48, 9.28] * 8
        i = 0
        title = Text("Parallelogram via Diagonal Midpoints", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.75
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        ax = Axes(x_range=[-1, 6, 1], y_range=[-1, 5, 1], x_length=5.6, y_length=4.2, axis_config={"include_tip": True}).shift(LEFT * 0.05 + DOWN * 0.15)
        xl = MathTex("x", font_size=24).next_to(ax.x_axis.get_end(), DOWN, 0.12)
        yl = MathTex("y", font_size=24).next_to(ax.y_axis.get_end(), LEFT, 0.12)
        A, B, C, Dp = ax.c2p(0, 0), ax.c2p(4, 0), ax.c2p(5, 3), ax.c2p(1, 3)
        poly = Polygon(A, B, C, Dp, color=BLUE, stroke_width=3)
        dts = VGroup(*[Dot(p, color=YELLOW) for p in (A, B, C, Dp)])
        labs = VGroup(MathTex("A(0,0)", font_size=22).next_to(A, DL, 0.1), MathTex("B(4,0)", font_size=22).next_to(B, DR, 0.1), MathTex("C(5,3)", font_size=22).next_to(C, UR, 0.1), MathTex("D(1,3)", font_size=22).next_to(Dp, UL, 0.1))
        cap = Text("Vertices read counterclockwise on the grid", font_size=22).to_edge(DOWN, buff=0.35)
        main = VGroup(ax, xl, yl, poly, dts, labs, cap)
        rt = 1.45
        self.play(Create(ax), Write(xl), Write(yl), Create(poly), FadeIn(dts), Write(labs), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        d1 = DashedLine(A, C, color=GREEN)
        d2 = DashedLine(B, Dp, color=GREEN)
        cap2 = Text("Draw diagonals AC and BD", font_size=22).to_edge(DOWN, buff=0.35)
        main2 = VGroup(ax, xl, yl, poly, dts, labs, d1, d2, cap2)
        rt = 0.35
        self.play(FadeOut(cap), run_time=rt)
        r0 = rt
        rt = 1.15
        self.play(Create(d1), Create(d2), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        M1 = ax.c2p(2.5, 1.5)
        M2 = ax.c2p(2.5, 1.5)
        md = Dot(M1, color=RED)
        mlab = MathTex(r"M_{AC}=\left(\tfrac{5}{2},\tfrac{3}{2}\right)", font_size=22, color=RED).next_to(md, UR, 0.15)
        mlab2 = MathTex(r"M_{BD}=\left(\tfrac{5}{2},\tfrac{3}{2}\right)", font_size=22, color=RED).next_to(md, DL, 0.15)
        cap3 = Text("Midpoints computed separately from each diagonal", font_size=22).to_edge(DOWN, buff=0.32)
        main3 = VGroup(ax, xl, yl, poly, dts, labs, d1, d2, md, mlab, mlab2, cap3)
        rt = 0.35
        self.play(FadeOut(cap2), run_time=rt)
        r0 = rt
        rt = 1.25
        self.play(FadeIn(md), Write(mlab), Write(mlab2), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        same = Text("Both midpoints coincide at (2.5, 1.5)", font_size=22, color=YELLOW).shift(UP * 1.45)
        cap4 = Text("Equal coordinates → same point in the plane", font_size=22).to_edge(DOWN, buff=0.35)
        main4 = VGroup(ax, xl, yl, poly, dts, labs, d1, d2, md, mlab, mlab2, same, cap4)
        rt = 0.35
        self.play(FadeOut(cap3), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(FadeIn(same), FadeIn(cap4), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        res = Text("Diagonals bisect each other ⇒ quadrilateral is a parallelogram", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(VGroup(ax, xl, yl, poly, dts, labs, d1, d2, md, mlab, mlab2, same, cap4)), run_time=rt)
        r0 = rt
        rt = 1.0
        self.play(FadeIn(res), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        axis = Text("Axes: x right, y up—labels offset so they never cover the plotted points", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(res), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(axis), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, axis)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "If diagonals of ABCD share the same midpoint, they bisect each other,\nso ABCD is a parallelogram (here both midpoints are (2.5, 1.5)).",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.1
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
