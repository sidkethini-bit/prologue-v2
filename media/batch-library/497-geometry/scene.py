"""Geometry scenes."""

from __future__ import annotations

import numpy as np
from manim import (
    BLUE,
    DOWN,
    GREEN,
    GREY_B,
    LEFT,
    ORANGE,
    PI,
    RED,
    RIGHT,
    TEAL,
    UP,
    WHITE,
    YELLOW,
    Angle,
    Arc,
    Circle,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    GrowFromCenter,
    Line,
    Polygon,
    Sector,
    Text,
    VGroup,
    Write,
)

from base import MAIN_CENTER, NarratedScene
from helpers import make_axes

U = 0.62  # world units per triangle unit


def _sq(p, q, n):
    """Square built on edge p->q, extruded by vector n (one side length)."""
    return [p, q, q + n, p + n]


class PythagoreanScene(NarratedScene):
    TITLE = "The Pythagorean Theorem"
    NARRATION = [
        "The Pythagorean theorem links the three sides of any right triangle.",
        "Here is a right triangle, with its right angle at the bottom-left corner.",
        "The two shorter sides are the legs. We call them a and b.",
        "The longest side, opposite the right angle, is the hypotenuse, c.",
        "Now we build a square outward on each of the three sides.",
        "The square on leg a has an area of a squared.",
        "The square on leg b has an area of b squared.",
        "The square on the hypotenuse has an area of c squared.",
        "The theorem says a squared plus b squared equals c squared.",
        "Let's test it with the classic three, four, five triangle: nine plus sixteen is twenty-five.",
        "In short, the two small squares together fill the large square exactly.",
        "It only ever works for right triangles.",
        "Remember the relationship: a squared plus b squared equals c squared.",
        "The hypotenuse, c, is always the longest side, opposite the right angle.",
        "And three, four, five is the example worth memorizing.",
    ]
    TAKEAWAY = [
        "Right triangles only",
        "a² + b² = c²",
        "c = hypotenuse (longest)",
        "3-4-5 is the classic",
    ]

    def _figure(self):
        a, b = 3.0, 4.0
        A = np.array([0.0, 0.0, 0.0])
        B = np.array([a * U, 0.0, 0.0])
        C = np.array([0.0, b * U, 0.0])

        tri = Polygon(A, B, C, color=WHITE, stroke_width=4)
        m = 0.3
        ra = Polygon(A, A + [m, 0, 0], A + [m, m, 0], A + [0, m, 0],
                     color=WHITE, stroke_width=2)

        na = np.array([0.0, -a * U, 0.0])
        nb = np.array([-b * U, 0.0, 0.0])
        hyp = C - B
        nc = np.array([hyp[1], -hyp[0], 0.0])
        nc = nc / np.linalg.norm(nc) * np.linalg.norm(hyp)

        sq_a = Polygon(*_sq(A, B, na), color=GREEN, fill_opacity=0.32, stroke_width=3)
        sq_b = Polygon(*_sq(C, A, nb), color=BLUE, fill_opacity=0.32, stroke_width=3)
        sq_c = Polygon(*_sq(B, C, nc), color=ORANGE, fill_opacity=0.32, stroke_width=3)

        la = Text("a", font_size=24, color=GREEN).move_to((A + B) / 2 + [0, 0.26, 0])
        lb = Text("b", font_size=24, color=BLUE).move_to((A + C) / 2 + [0.26, 0, 0])
        lc = Text("c", font_size=24, color=ORANGE).move_to((B + C) / 2 + [0.28, 0.28, 0])
        aa = Text("a²", font_size=26, color=GREEN).move_to(sq_a.get_center())
        ab = Text("b²", font_size=26, color=BLUE).move_to(sq_b.get_center())
        ac = Text("c²", font_size=28, color=ORANGE).move_to(sq_c.get_center())
        return dict(tri=tri, ra=ra, sq_a=sq_a, sq_b=sq_b, sq_c=sq_c,
                    la=la, lb=lb, lc=lc, aa=aa, ab=ab, ac=ac)

    def content(self):
        f = self._figure()
        figure = VGroup(f["sq_a"], f["sq_b"], f["sq_c"], f["tri"], f["ra"],
                        f["la"], f["lb"], f["lc"], f["aa"], f["ab"], f["ac"])
        self.fit_main(figure, max_w=7.2, max_h=5.0)
        figure.move_to([-3.1, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(f["tri"])])
        self.beat(2, anims=[Create(f["ra"]), Write(f["la"]), Write(f["lb"])])
        self.beat(3, anims=[Write(f["lc"])])
        self.beat(4)
        self.beat(5, anims=[Create(f["sq_a"]), FadeIn(f["aa"])])
        self.beat(6, anims=[Create(f["sq_b"]), FadeIn(f["ab"])])
        self.beat(7, anims=[Create(f["sq_c"]), FadeIn(f["ac"])])

        eq = Text("a² + b² = c²", font_size=36, color=YELLOW).move_to([3.6, 1.7, 0])
        self.beat(8, anims=[Write(eq)])

        ex = VGroup(
            Text("3² + 4² = 5²", font_size=30, color=WHITE),
            Text("9 + 16 = 25", font_size=30, color=GREEN),
        ).arrange(DOWN, buff=0.35).move_to([3.6, 0.2, 0])
        self.beat(9, anims=[FadeIn(ex, shift=DOWN * 0.2)])

        side = VGroup(eq, ex)
        self.finish(figure, clear=side)


class CircleAreaScene(NarratedScene):
    TITLE = "Area of a Circle"
    NARRATION = [
        "A circle's area is set entirely by one number: its radius.",
        "Here is a circle with radius r, measured from the center to the edge.",
        "The area equals pi times the radius squared.",
        "Pi is the constant about three point one four one six.",
        "Because r is squared, doubling the radius makes the area four times bigger.",
        "Let's try a circle with radius three units.",
        "Area is pi times three squared, which is nine pi, about twenty-eight point three.",
        "So area always scales with the square of the radius.",
        "A equals pi r squared.",
        "Pi is roughly three point one four.",
        "Double the radius for four times the area.",
        "The radius runs from center to edge.",
    ]
    TAKEAWAY = ["A = π r²", "π ≈ 3.14159", "Double r → 4× area", "r: center to edge"]

    def content(self):
        R = 1.9
        circ = Circle(radius=R, color=BLUE, fill_opacity=0.25, stroke_width=4)
        ctr = Dot(circ.get_center(), radius=0.05, color=WHITE)
        rad = Line(circ.get_center(), circ.get_center() + [R, 0, 0],
                   color=YELLOW, stroke_width=4)
        rlab = Text("r", font_size=26, color=YELLOW).next_to(rad, UP, buff=0.12)
        big = Circle(radius=2 * R, color=GREY_B, stroke_width=2).move_to(circ.get_center())
        biglab = Text("2r → 4× area", font_size=22, color=GREY_B).next_to(big, UP, buff=0.1)

        figure = VGroup(big, circ, ctr, rad, rlab, biglab)
        self.fit_main(figure, max_w=6.6, max_h=5.0)
        figure.move_to([-3.0, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(circ), FadeIn(ctr)])
        self.beat(2, anims=[Create(rad), Write(rlab)])
        formula = Text("A = π r²", font_size=40, color=YELLOW).move_to([3.4, 1.8, 0])
        self.beat(3, anims=[Write(formula)])
        pitext = Text("π ≈ 3.14159", font_size=28, color=WHITE).move_to([3.4, 0.9, 0])
        self.beat(4, anims=[Create(big), FadeIn(biglab), FadeIn(pitext)])
        ex = Text("r = 3", font_size=30, color=WHITE).move_to([3.4, 0.0, 0])
        self.beat(5, anims=[FadeIn(ex, shift=DOWN * 0.2)])
        comp = Text("A = π·3² = 9π ≈ 28.3", font_size=28, color=GREEN).move_to([3.4, -0.9, 0])
        self.beat(6, anims=[Write(comp)])

        self.finish(figure, clear=VGroup(formula, pitext, ex, comp))


class TriangleAngleSumScene(NarratedScene):
    TITLE = "Angles in a Triangle"
    NARRATION = [
        "The three angles inside any triangle add up to the same total.",
        "Start with a triangle and look at its three corners.",
        "Call the interior angles a, b, and c.",
        "No matter the shape, a plus b plus c equals 180 degrees.",
        "To see why, place the three angles side by side at one point.",
        "Together they sweep out a straight line, which is exactly 180 degrees.",
        "For example, fifty plus sixty plus seventy makes 180.",
        "So once you know two angles, subtraction gives the third.",
        "The angles always sum to 180°.",
        "This holds for every triangle.",
        "A straight line measures 180°.",
        "Subtract two known angles to find the third.",
    ]
    TAKEAWAY = ["Angles sum to 180°", "True for any triangle",
                "Straight line = 180°", "Subtract to find one"]

    def content(self):
        P = np.array([-2.1, -1.0, 0.0])
        Q = np.array([2.2, -1.0, 0.0])
        Rv = np.array([-0.2, 1.9, 0.0])
        tri = Polygon(P, Q, Rv, color=WHITE, stroke_width=4)
        lPQ, lQP = Line(P, Q), Line(Q, P)
        lPR = Line(P, Rv)
        lQR = Line(Q, Rv)
        lRP = Line(Rv, P)
        lRQ = Line(Rv, Q)
        ang_a = Angle(lPQ, lPR, radius=0.55, color=GREEN)
        ang_b = Angle(lQR, lQP, radius=0.55, color=BLUE)
        ang_c = Angle(lRP, lRQ, radius=0.55, color=ORANGE)
        la = Text("a", font_size=24, color=GREEN).next_to(ang_a, RIGHT, buff=0.08)
        lb = Text("b", font_size=24, color=BLUE).next_to(ang_b, LEFT, buff=0.08)
        lc = Text("c", font_size=24, color=ORANGE).next_to(ang_c, DOWN, buff=0.08)

        # straight-angle wedge demo (exact 50/60/70)
        apex = np.array([0.0, -2.2, 0.0])
        base = Line(apex + [-2.4, 0, 0], apex + [2.4, 0, 0], color=GREY_B, stroke_width=3)
        degs = [(50, GREEN), (60, BLUE), (70, ORANGE)]
        start = 0
        wedges = VGroup()
        for d, col in degs:
            sec = Sector(radius=1.1, angle=d * np.pi / 180,
                         start_angle=start * np.pi / 180, color=col,
                         fill_opacity=0.5, stroke_width=1).move_arc_center_to(apex)
            wedges.add(sec)
            start += d

        figure = VGroup(tri, ang_a, ang_b, ang_c, la, lb, lc, base, wedges)
        self.fit_main(figure, max_w=6.8, max_h=5.0)
        figure.move_to([-2.7, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(tri)])
        self.beat(2, anims=[Create(VGroup(ang_a, ang_b, ang_c)),
                            Write(VGroup(la, lb, lc))])
        eq = Text("a + b + c = 180°", font_size=34, color=YELLOW).move_to([3.4, 1.7, 0])
        self.beat(3, anims=[Write(eq)])
        self.beat(4, anims=[Create(base), GrowFromCenter(wedges)])
        straight = Text("straight angle = 180°", font_size=24, color=GREY_B).move_to([3.4, 0.5, 0])
        self.beat(5, anims=[FadeIn(straight)])
        ex = Text("50° + 60° + 70° = 180°", font_size=26, color=GREEN).move_to([3.4, -0.4, 0])
        self.beat(6, anims=[Write(ex)])

        self.finish(figure, clear=VGroup(eq, straight, ex))


class CircumferencePiScene(NarratedScene):
    TITLE = "Circumference and π"
    NARRATION = [
        "Pi connects a circle's width to the distance around it.",
        "Here is a circle with diameter d straight across the middle.",
        "The distance all the way around is the circumference, C.",
        "The circumference equals pi times the diameter, or two pi times the radius.",
        "Unrolled, the circumference is about three point one four diameters long.",
        "That ratio, circumference over diameter, is exactly pi for every circle.",
        "For a diameter of four, C is four pi, about twelve point six.",
        "So pi is built into the shape of every circle.",
        "C = π d = 2π r.",
        "π ≈ 3.14159.",
        "C ÷ d = π for any circle.",
        "Circumference is the distance around.",
    ]
    TAKEAWAY = ["C = πd = 2πr", "π ≈ 3.14159", "C ÷ d = π always", "C = distance around"]

    def content(self):
        R = 1.3
        circ = Circle(radius=R, color=TEAL, stroke_width=4)
        diam = Line(circ.get_left(), circ.get_right(), color=YELLOW, stroke_width=3)
        dlab = Text("d", font_size=24, color=YELLOW).next_to(diam, UP, buff=0.08)
        top = VGroup(circ, diam, dlab).move_to([0, 1.1, 0])

        d_world = 2 * R
        L = PI * d_world
        bar = Line([-L / 2, -1.4, 0], [L / 2, -1.4, 0], color=TEAL, stroke_width=4)
        ticks = VGroup()
        x = -L / 2
        seg = 0
        while seg < 3:
            ticks.add(Line([x, -1.55, 0], [x, -1.25, 0], color=YELLOW, stroke_width=2))
            x += d_world
            seg += 1
        ticks.add(Line([L / 2, -1.55, 0], [L / 2, -1.25, 0], color=GREY_B, stroke_width=2))
        barlab = Text("C ≈ 3.14 diameters", font_size=22, color=GREY_B).next_to(bar, DOWN, buff=0.15)

        figure = VGroup(top, bar, ticks, barlab)
        self.fit_main(figure, max_w=6.8, max_h=5.0)
        figure.move_to([-2.9, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(circ), Create(diam), Write(dlab)])
        ctext = Text("C = circumference", font_size=24, color=TEAL).move_to([3.4, 1.9, 0])
        self.beat(2, anims=[FadeIn(ctext)])
        formula = Text("C = π d = 2π r", font_size=34, color=YELLOW).move_to([3.4, 1.0, 0])
        self.beat(3, anims=[Write(formula)])
        self.beat(4, anims=[Create(bar), Create(ticks), FadeIn(barlab)])
        ratio = Text("C / d = π", font_size=30, color=WHITE).move_to([3.4, 0.0, 0])
        self.beat(5, anims=[Write(ratio)])
        ex = Text("d = 4 → C = 4π ≈ 12.6", font_size=26, color=GREEN).move_to([3.4, -0.9, 0])
        self.beat(6, anims=[Write(ex)])

        self.finish(figure, clear=VGroup(ctext, formula, ratio, ex))


class SimilarTrianglesScene(NarratedScene):
    TITLE = "Similar Triangles"
    NARRATION = [
        "Similar triangles have the same shape but different sizes.",
        "Here is a small triangle with sides three, four, and five.",
        "Now scale every side by the same factor to get a bigger one.",
        "Because the angles are unchanged, the triangles are similar.",
        "Each pair of matching sides shares one constant ratio, k.",
        "Here the larger sides are six, eight, ten, so k equals two.",
        "That means each big side is exactly twice its small partner.",
        "So knowing the ratio lets you find any missing side.",
        "Similar = same shape, different size.",
        "Matching angles stay equal.",
        "Sides scale by a constant k.",
        "Use k to solve for unknowns.",
    ]
    TAKEAWAY = ["Same shape, scaled", "Equal angles", "Sides share ratio k", "Use k to solve"]

    def _tri(self, scale, color):
        A = np.array([0.0, 0.0, 0.0])
        B = np.array([1.5 * scale, 0.0, 0.0])
        C = np.array([0.0, 2.0 * scale, 0.0])
        return Polygon(A, B, C, color=color, stroke_width=4, fill_opacity=0.12)

    def content(self):
        small = self._tri(0.7, GREEN)
        slab = Text("3, 4, 5", font_size=22, color=GREEN).next_to(small, DOWN, buff=0.15)
        big = self._tri(1.4, ORANGE)
        blab = Text("6, 8, 10", font_size=22, color=ORANGE).next_to(big, DOWN, buff=0.15)
        small_g = VGroup(small, slab).move_to([-1.6, MAIN_CENTER, 0])
        big_g = VGroup(big, blab).move_to([1.6, MAIN_CENTER, 0])

        figure = VGroup(small_g, big_g)
        self.fit_main(figure, max_w=6.6, max_h=5.0)
        figure.move_to([-2.9, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(small), Write(slab)])
        self.beat(2, anims=[Create(big), Write(blab)])
        same = Text("same angles", font_size=26, color=WHITE).move_to([3.4, 1.8, 0])
        self.beat(3, anims=[FadeIn(same)])
        kdef = Text("k = ratio of sides", font_size=30, color=YELLOW).move_to([3.4, 0.9, 0])
        self.beat(4, anims=[Write(kdef)])
        kval = Text("6/3 = 8/4 = 10/5 = 2", font_size=26, color=GREEN).move_to([3.4, 0.0, 0])
        self.beat(5, anims=[Write(kval)])
        note = Text("k = 2", font_size=34, color=YELLOW).move_to([3.4, -0.9, 0])
        self.beat(6, anims=[FadeIn(note)])

        self.finish(figure, clear=VGroup(same, kdef, kval, note))


class DistanceFormulaScene(NarratedScene):
    TITLE = "The Distance Formula"
    NARRATION = [
        "The distance formula measures the straight-line gap between two points.",
        "Plot two points, A and B, on the coordinate plane.",
        "Connect them with a straight segment — that's the distance we want.",
        "Drop a horizontal leg, delta x, and a vertical leg, delta y.",
        "These legs form a right triangle, so we can use the Pythagorean theorem.",
        "Distance equals the square root of delta x squared plus delta y squared.",
        "If delta x is three and delta y is four, then d is the root of nine plus sixteen.",
        "That's the square root of twenty-five, which is exactly five.",
        "d = √(Δx² + Δy²).",
        "It's just Pythagoras on a grid.",
        "Δx = x₂ − x₁, Δy = y₂ − y₁.",
        "Distance is always positive.",
    ]
    TAKEAWAY = ["d = √(Δx²+Δy²)", "Pythagoras on a grid", "Δx, Δy from coords", "Always positive"]

    def content(self):
        ax, labels = make_axes([0, 6, 1], [0, 7, 1], x_len=4.6, y_len=4.4)
        A = ax.c2p(1, 2)
        B = ax.c2p(4, 6)
        dotA = Dot(A, color=GREEN)
        dotB = Dot(B, color=ORANGE)
        tA = Text("A(1,2)", font_size=20, color=GREEN).next_to(dotA, DOWN, buff=0.1)
        tB = Text("B(4,6)", font_size=20, color=ORANGE).next_to(dotB, UP, buff=0.1)
        seg = Line(A, B, color=YELLOW, stroke_width=4)
        legx = DashedLine(A, ax.c2p(4, 2), color=GREY_B)
        legy = DashedLine(ax.c2p(4, 2), B, color=GREY_B)
        dx = Text("Δx = 3", font_size=20, color=WHITE).next_to(legx, DOWN, buff=0.1)
        dy = Text("Δy = 4", font_size=20, color=WHITE).next_to(legy, RIGHT, buff=0.1)

        figure = VGroup(ax, labels, dotA, dotB, tA, tB, seg, legx, legy, dx, dy)
        self.fit_main(figure, max_w=6.6, max_h=5.0)
        figure.move_to([-3.0, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), FadeIn(VGroup(dotA, dotB, tA, tB))])
        self.beat(2, anims=[Create(seg)])
        self.beat(3, anims=[Create(legx), Create(legy), Write(VGroup(dx, dy))])
        formula = Text("d = √(Δx² + Δy²)", font_size=32, color=YELLOW).move_to([3.4, 1.6, 0])
        self.beat(4, anims=[Write(formula)])
        sub = Text("d = √(3² + 4²)", font_size=28, color=WHITE).move_to([3.4, 0.6, 0])
        self.beat(5, anims=[Write(sub)])
        comp = Text("= √25 = 5", font_size=30, color=GREEN).move_to([3.4, -0.4, 0])
        self.beat(6, anims=[Write(comp)])

        self.finish(figure, clear=VGroup(formula, sub, comp))


class PolygonAnglesScene(NarratedScene):
    TITLE = "Polygon Interior Angles"
    NARRATION = [
        "There's a simple formula for the angles inside any polygon.",
        "Take a pentagon — a five-sided shape.",
        "Pick one corner and draw diagonals, splitting it into triangles.",
        "A shape with n sides always breaks into n minus two triangles.",
        "Each triangle holds 180 degrees, so the total is n minus two times 180.",
        "For the pentagon, that's three triangles.",
        "Three times 180 gives 540 degrees in total.",
        "So a pentagon's interior angles add up to 540 degrees.",
        "Sum = (n − 2) · 180°.",
        "Split the shape into triangles.",
        "You always get n − 2 triangles.",
        "A pentagon totals 540°.",
    ]
    TAKEAWAY = ["Sum = (n−2)·180°", "Split into triangles", "n−2 triangles", "Pentagon = 540°"]

    def content(self):
        verts = [np.array([np.cos(a) * 1.8, np.sin(a) * 1.8, 0])
                 for a in np.linspace(np.pi / 2, np.pi / 2 + 2 * np.pi, 6)[:-1]]
        poly = Polygon(*verts, color=WHITE, stroke_width=4)
        v0 = verts[0]
        diags = VGroup(
            Line(v0, verts[2], color=YELLOW, stroke_width=3),
            Line(v0, verts[3], color=YELLOW, stroke_width=3),
        )

        figure = VGroup(poly, diags)
        self.fit_main(figure, max_w=6.0, max_h=5.0)
        figure.move_to([-3.0, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(poly)])
        self.beat(2, anims=[Create(diags), poly.animate.set_fill(TEAL, opacity=0.1)])
        formula = Text("Sum = (n − 2) · 180°", font_size=32, color=YELLOW).move_to([3.4, 1.7, 0])
        self.beat(3, anims=[Write(formula)])
        n5 = Text("n = 5", font_size=28, color=WHITE).move_to([3.4, 0.6, 0])
        self.beat(4, anims=[FadeIn(n5)])
        tri = Text("5 − 2 = 3 triangles", font_size=26, color=WHITE).move_to([3.4, -0.2, 0])
        self.beat(5, anims=[FadeIn(tri)])
        comp = Text("3 × 180° = 540°", font_size=30, color=GREEN).move_to([3.4, -1.1, 0])
        self.beat(6, anims=[Write(comp)])

        self.finish(figure, clear=VGroup(formula, n5, tri, comp))
