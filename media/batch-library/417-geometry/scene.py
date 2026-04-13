from manim import *
import numpy as np


def corner_square(corner, d1, d2, s=0.18, col=YELLOW):
    p = corner + d1 * s + d2 * s
    return Polygon(corner, corner + d1 * s, p, corner + d2 * s, color=col, stroke_width=2)


def edge_tick(p0, p1, n=1, scale=0.12):
    mid = (p0 + p1) / 2
    v = p1 - p0
    pv = np.array([-v[1], v[0], 0.0], dtype=float)
    pv = pv / np.linalg.norm(pv[:2]) * scale
    if n == 1:
        return Line(mid - pv, mid + pv, stroke_width=2)
    u = (p1 - p0) * 0.08
    return VGroup(
        Line(mid - pv * 0.6 - u, mid + pv * 0.6 - u, stroke_width=2),
        Line(mid - pv * 0.6 + u, mid + pv * 0.6 + u, stroke_width=2),
    )


class GenScene417(Scene):
    def construct(self):
        D = [6.72, 7.53, 7.75, 6.91, 4.92, 7.75, 10.32, 8.08] * 8
        title = Text("Types of quadrilaterals", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)
        p0, p1, p2, p3 = (
            np.array([-2.0, -0.6, 0.0]),
            np.array([1.0, -0.6, 0.0]),
            np.array([1.8, 1.0, 0.0]),
            np.array([-1.2, 1.0, 0.0]),
        )
        para = Polygon(p0, p1, p2, p3, color=BLUE)
        m01, m12 = (p0 + p1) / 2, (p1 + p2) / 2
        m23, m30 = (p2 + p3) / 2, (p3 + p0) / 2
        a1 = DoubleArrow(m01 + DOWN * 0.35, m23 + DOWN * 0.35, buff=0, color=WHITE)
        a2 = DoubleArrow(m12 + RIGHT * 0.35, m30 + LEFT * 0.35, buff=0, color=WHITE)
        lb = Text("Parallelogram: both pairs of opposite sides parallel", font_size=22).to_edge(DOWN, buff=0.35)
        g = VGroup(para, a1, a2, lb)
        rt = 1.1
        self.play(Create(para), Create(a1), Create(a2), Write(lb), run_time=rt)
        self.wait(D[1] - rt)
        q0, q1, q2, q3 = map(
            np.array,
            [(-2.0, -1.0, 0.0), (2.0, -1.0, 0.0), (2.0, 1.0, 0.0), (-2.0, 1.0, 0.0)],
        )
        rect = Polygon(q0, q1, q2, q3, color=GREEN)
        sqs = VGroup(
            corner_square(q0, RIGHT, UP),
            corner_square(q1, LEFT, UP),
            corner_square(q2, LEFT, DOWN),
            corner_square(q3, RIGHT, DOWN),
        )
        lb2 = Text("Rectangle: four right angles", font_size=22).to_edge(DOWN, buff=0.35)
        rt = 1.0
        self.play(FadeOut(g), Create(rect), Create(sqs), Write(lb2), run_time=rt)
        self.wait(D[2] - rt)
        r0, r1, r2, r3 = (
            np.array([0.0, -1.6, 0.0]),
            np.array([1.35, 0.0, 0.0]),
            np.array([0.0, 1.6, 0.0]),
            np.array([-1.35, 0.0, 0.0]),
        )
        rho = Polygon(r0, r1, r2, r3, color=ORANGE)
        ticks = VGroup(
            edge_tick(r0, r1, 2),
            edge_tick(r1, r2, 2),
            edge_tick(r2, r3, 2),
            edge_tick(r3, r0, 2),
        )
        lb3 = Text("Rhombus: all sides equal", font_size=22).to_edge(DOWN, buff=0.35)
        rt = 1.0
        self.play(FadeOut(VGroup(rect, sqs, lb2)), Create(rho), Create(ticks), Write(lb3), run_time=rt)
        self.wait(D[3] - rt)
        s = 1.4
        s0, s1, s2, s3 = (
            np.array([-s, -s, 0.0]),
            np.array([s, -s, 0.0]),
            np.array([s, s, 0.0]),
            np.array([-s, s, 0.0]),
        )
        squ = Polygon(s0, s1, s2, s3, color=PURPLE)
        sqc = VGroup(
            corner_square(s0, RIGHT, UP, s=0.16),
            corner_square(s1, LEFT, UP, s=0.16),
            corner_square(s2, LEFT, DOWN, s=0.16),
            corner_square(s3, RIGHT, DOWN, s=0.16),
        )
        st = VGroup(edge_tick(s0, s1, 1), edge_tick(s1, s2, 1), edge_tick(s2, s3, 1), edge_tick(s3, s0, 1))
        lb4 = Text("Square: equal sides and four right angles", font_size=22).to_edge(DOWN, buff=0.35)
        rt = 1.0
        self.play(FadeOut(VGroup(rho, ticks, lb3)), Create(squ), Create(sqc), Create(st), Write(lb4), run_time=rt)
        self.wait(D[4] - rt)
        t0, t1, t2, t3 = (
            np.array([-2.2, -1.1, 0.0]),
            np.array([2.2, -1.1, 0.0]),
            np.array([1.0, 1.1, 0.0]),
            np.array([-1.0, 1.1, 0.0]),
        )
        trap = Polygon(t0, t1, t2, t3, color=TEAL)
        mtb, mtt = (t0 + t1) / 2, (t2 + t3) / 2
        at = DoubleArrow(mtb + DOWN * 0.4, mtt + UP * 0.4, buff=0, color=WHITE)
        lb5 = Text("Trapezoid: exactly one pair of parallel sides", font_size=22).to_edge(DOWN, buff=0.35)
        rt = 1.0
        self.play(FadeOut(VGroup(squ, sqc, st, lb4)), Create(trap), Create(at), Write(lb5), run_time=rt)
        self.wait(D[5] - rt)
        rec = Text(
            "Square ⊂ Rectangle ∩ Rhombus; both are parallelograms;\ntrapezoid allows only one parallel pair.",
            font_size=22,
        )
        rt = 1.0
        self.play(FadeOut(VGroup(trap, at, lb5)), Write(rec), run_time=rt)
        self.wait(D[6] - rt)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text(
            "Mark parallel pairs, right-angle corners, and equal-side ticks\nto tell parallelograms, rectangles, rhombi, squares, and trapezoids apart.",
            font_size=22,
        )
        rt = 1.0
        self.play(FadeOut(rec), FadeOut(title), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
