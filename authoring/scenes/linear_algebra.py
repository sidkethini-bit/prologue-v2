"""Linear algebra scenes."""

from __future__ import annotations

import numpy as np
from manim import (
    BLUE,
    DOWN,
    GREEN,
    GREY_B,
    LEFT,
    ORANGE,
    PURPLE,
    RIGHT,
    TEAL,
    UP,
    WHITE,
    YELLOW,
    Arrow,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    Polygon,
    Text,
    Transform,
    VGroup,
    Write,
)

from base import MAIN_CENTER, NarratedScene
from helpers import make_axes


def vec(ax, x, y, color, sw=5):
    return Arrow(ax.c2p(0, 0), ax.c2p(x, y), buff=0, color=color, stroke_width=sw,
                 max_tip_length_to_length_ratio=0.18)


class VectorBasicsScene(NarratedScene):
    TITLE = "Vectors: Length & Direction"
    NARRATION = [
        "A vector is an arrow with both a length and a direction.",
        "Here is a vector pointing to the coordinates three, four.",
        "We can break it into components: three across and four up.",
        "Its length, or magnitude, comes from the Pythagorean theorem.",
        "The square root of three squared plus four squared is five.",
        "The angle it makes with the x-axis gives its direction.",
        "So this is a vector of length five at that angle.",
        "Length plus direction define it completely.",
        "Vector = length + direction.",
        "|v| = √(x² + y²).",
        "Here the magnitude is 5.",
        "Components: 3 across, 4 up.",
    ]
    TAKEAWAY = ["Length + direction", "|v| = √(x²+y²)", "Here |v| = 5", "Components 3 & 4"]

    def content(self):
        ax, labels = make_axes([-1, 5, 1], [-1, 5, 1], x_len=4.8, y_len=4.4)
        v = vec(ax, 3, 4, YELLOW)
        legx = DashedLine(ax.c2p(0, 0), ax.c2p(3, 0), color=ORANGE)
        legy = DashedLine(ax.c2p(3, 0), ax.c2p(3, 4), color=GREEN)
        lx = Text("3", font_size=20, color=ORANGE).next_to(legx, DOWN, buff=0.1)
        ly = Text("4", font_size=20, color=GREEN).next_to(legy, RIGHT, buff=0.1)

        figure = VGroup(ax, labels, v, legx, legy, lx, ly)
        self.fit_main(figure, max_w=6.0, max_h=5.0)
        figure.move_to([-3.0, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(v)])
        self.beat(2, anims=[Create(legx), Create(legy), FadeIn(VGroup(lx, ly))])
        self.beat(3)
        mag = Text("|v| = √(3² + 4²)", font_size=28, color=YELLOW).move_to([3.2, 1.4, 0])
        self.beat(4, anims=[Write(mag)])
        res = Text("= √25 = 5", font_size=30, color=GREEN).move_to([3.2, 0.4, 0])
        self.beat(5, anims=[Write(res)])
        self.beat(6)
        self.finish(figure, clear=VGroup(mag, res))


class VectorAddScene(NarratedScene):
    TITLE = "Vector Addition"
    NARRATION = [
        "Adding two vectors has a beautiful geometric meaning.",
        "Start with vector u pointing to three, one.",
        "And vector v pointing to one, two.",
        "To add them, slide v so its tail sits on u's tip.",
        "The sum is the arrow from the origin to where v now ends.",
        "Reading it off, the result points to four, three.",
        "So the components simply add together.",
        "It's the tip-to-tail rule.",
        "Place tip to tail.",
        "Sum = origin to final tip.",
        "Components add.",
        "(3,1)+(1,2) = (4,3).",
    ]
    TAKEAWAY = ["Tip-to-tail rule", "Origin → final tip", "Components add", "(3,1)+(1,2)=(4,3)"]

    def content(self):
        ax, labels = make_axes([-1, 5, 1], [-1, 5, 1], x_len=4.8, y_len=4.4)
        u = vec(ax, 3, 1, BLUE)
        v = vec(ax, 1, 2, ORANGE)
        v_shift = Arrow(ax.c2p(3, 1), ax.c2p(4, 3), buff=0, color=ORANGE, stroke_width=5,
                        max_tip_length_to_length_ratio=0.25)
        res = vec(ax, 4, 3, YELLOW)
        ul = Text("u", font_size=22, color=BLUE).next_to(ax.c2p(1.5, 0.5), DOWN, buff=0.05)
        vl = Text("v", font_size=22, color=ORANGE).next_to(ax.c2p(0.5, 1), LEFT, buff=0.05)

        figure = VGroup(ax, labels, u, v, ul, vl)
        self.fit_main(figure, max_w=6.0, max_h=5.0)
        figure.move_to([-3.0, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(u), FadeIn(ul)])
        self.beat(2, anims=[Create(v), FadeIn(vl)])
        self.beat(3, anims=[Transform(v, v_shift)])
        self.beat(4, anims=[Create(res)])
        comp = Text("(3,1) + (1,2)", font_size=28, color=WHITE).move_to([3.2, 1.0, 0])
        self.beat(5, anims=[FadeIn(comp)])
        eq = Text("= (4, 3)", font_size=30, color=GREEN).move_to([3.2, 0.1, 0])
        self.beat(6, anims=[Write(eq)])
        self.finish(VGroup(figure, res), clear=VGroup(comp, eq))


class DotProductScene(NarratedScene):
    TITLE = "The Dot Product"
    NARRATION = [
        "The dot product turns two vectors into a single number.",
        "Picture vectors u and v sharing a common starting point.",
        "One formula uses their lengths and the angle between them.",
        "It equals the magnitude of u times v times the cosine of the angle.",
        "An equivalent formula just multiplies and adds components.",
        "That is u-one v-one plus u-two v-two.",
        "The result measures how much the two vectors point the same way.",
        "If they're perpendicular, the dot product is exactly zero.",
        "u·v = |u||v|cos θ.",
        "= u₁v₁ + u₂v₂.",
        "Measures alignment.",
        "0 means perpendicular.",
    ]
    TAKEAWAY = ["u·v = |u||v|cosθ", "= u₁v₁ + u₂v₂", "Measures alignment", "0 → perpendicular"]

    def content(self):
        ax, labels = make_axes([-1, 5, 1], [-1, 5, 1], x_len=4.6, y_len=4.4)
        u = vec(ax, 4, 1, BLUE)
        v = vec(ax, 2, 3, ORANGE)
        ul = Text("u", font_size=22, color=BLUE).next_to(ax.c2p(4, 1), RIGHT, buff=0.05)
        vl = Text("v", font_size=22, color=ORANGE).next_to(ax.c2p(2, 3), UP, buff=0.05)

        figure = VGroup(ax, labels, u, v, ul, vl)
        self.fit_main(figure, max_w=5.8, max_h=5.0)
        figure.move_to([-3.1, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(u), FadeIn(ul)])
        self.beat(2, anims=[Create(v), FadeIn(vl)])
        f1 = Text("u·v = |u||v| cos θ", font_size=28, color=YELLOW).move_to([3.2, 1.5, 0])
        self.beat(3, anims=[Write(f1)])
        self.beat(4)
        f2 = Text("= u₁v₁ + u₂v₂", font_size=28, color=WHITE).move_to([3.2, 0.5, 0])
        self.beat(5, anims=[Write(f2)])
        perp = Text("0 → perpendicular", font_size=24, color=GREEN).move_to([3.2, -0.5, 0])
        self.beat(6, anims=[FadeIn(perp)])
        self.finish(figure, clear=VGroup(f1, f2, perp))


class ScalarMultScene(NarratedScene):
    TITLE = "Scalar Multiplication"
    NARRATION = [
        "Multiplying a vector by a number is called scalar multiplication.",
        "Start with a vector v.",
        "Multiplying by two stretches it to twice the length.",
        "Multiplying by one half shrinks it to half the length.",
        "Multiplying by negative one flips it to point the opposite way.",
        "Through it all, the vector stays on the same line.",
        "Only its length and sign change, never its underlying direction line.",
        "That is scalar multiplication.",
        "Scalars scale length.",
        "2v: twice as long.",
        "½v: half as long.",
        "−v: flipped around.",
    ]
    TAKEAWAY = ["Scalars scale length", "2v: twice as long", "½v: half", "−v: flipped"]

    def content(self):
        ax, labels = make_axes([-4, 4, 1], [-3, 3, 1], x_len=5.6, y_len=4.0)
        base = vec(ax, 1.5, 1.0, WHITE)
        two = vec(ax, 3.0, 2.0, BLUE, sw=4)
        half = vec(ax, 0.75, 0.5, GREEN, sw=6)
        neg = vec(ax, -1.5, -1.0, ORANGE, sw=4)

        figure = VGroup(ax, labels, base)
        self.fit_main(figure, max_w=6.4, max_h=4.6)
        figure.move_to([-2.6, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(base)])
        self.beat(2)
        l2 = Text("2v", font_size=26, color=BLUE).move_to([3.2, 1.5, 0])
        self.beat(3, anims=[Create(two), FadeIn(l2)])
        lh = Text("½v", font_size=26, color=GREEN).move_to([3.2, 0.6, 0])
        self.beat(4, anims=[Create(half), FadeIn(lh)])
        ln = Text("−v", font_size=26, color=ORANGE).move_to([3.2, -0.3, 0])
        self.beat(5, anims=[Create(neg), FadeIn(ln)])
        self.beat(6)
        self.finish(VGroup(figure, two, half, neg), clear=VGroup(l2, lh, ln))


class SpanScene(NarratedScene):
    TITLE = "Linear Combinations & Span"
    NARRATION = [
        "Two vectors can build a whole world of new vectors.",
        "Here are two vectors, v-one and v-two.",
        "Scale each by any amount, then add them together.",
        "For example, two of v-one plus one of v-two lands here.",
        "Different amounts reach completely different points.",
        "In fact, every point in the plane is some such combination.",
        "The set of all of them is called the span.",
        "Two independent vectors span the entire plane.",
        "Scale, then add the vectors.",
        "a·v₁ + b·v₂.",
        "Span = all you can reach.",
        "Two independent → whole plane.",
    ]
    TAKEAWAY = ["Scale then add", "a·v₁ + b·v₂", "Span = all reachable", "Two indep. → plane"]

    def content(self):
        ax, labels = make_axes([-1, 5, 1], [-1, 5, 1], x_len=4.8, y_len=4.4)
        v1 = vec(ax, 2, 1, BLUE)
        v2 = vec(ax, 1, 2, ORANGE)
        l1 = Text("v₁", font_size=22, color=BLUE).next_to(ax.c2p(2, 1), RIGHT, buff=0.05)
        l2 = Text("v₂", font_size=22, color=ORANGE).next_to(ax.c2p(1, 2), UP, buff=0.05)
        lattice = VGroup()
        for a in range(0, 3):
            for b in range(0, 3):
                x, y = a * 2 + b * 1, a * 1 + b * 2
                if 0 <= x <= 4.6 and 0 <= y <= 4.6:
                    lattice.add(Dot(ax.c2p(x, y), radius=0.05, color=GREY_B))
        combo = Dot(ax.c2p(5 if False else 2 * 2 + 1, 2 * 1 + 2), radius=0.08, color=YELLOW)

        figure = VGroup(ax, labels, v1, v2, l1, l2)
        self.fit_main(figure, max_w=6.0, max_h=5.0)
        figure.move_to([-3.0, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(v1), Create(v2),
                            FadeIn(VGroup(l1, l2))])
        self.beat(2)
        expr = Text("2·v₁ + 1·v₂", font_size=28, color=YELLOW).move_to([3.2, 1.3, 0])
        self.beat(3, anims=[FadeIn(combo, scale=0.5), FadeIn(expr)])
        self.beat(4, anims=[FadeIn(lattice, lag_ratio=0.1)])
        self.beat(5)
        span = Text("span = whole plane", font_size=26, color=GREEN).move_to([3.2, -0.3, 0])
        self.beat(6, anims=[FadeIn(span)])
        self.finish(VGroup(figure, combo, lattice), clear=VGroup(expr, span))


class MatrixTransformScene(NarratedScene):
    TITLE = "Matrices as Transformations"
    NARRATION = [
        "A matrix is a recipe for transforming all of space at once.",
        "Begin with the unit square and the basis vectors i-hat and j-hat.",
        "The matrix's two columns say where i-hat and j-hat must land.",
        "Apply it, and the square shears into a parallelogram.",
        "Every grid line stays perfectly straight and evenly spaced.",
        "And the origin never moves.",
        "Those properties are exactly what makes it a linear transformation.",
        "Matrices reshape space in a controlled way.",
        "Matrix transforms space.",
        "Columns = images of î, ĵ.",
        "Lines stay straight.",
        "Origin stays fixed.",
    ]
    TAKEAWAY = ["Transforms space", "Columns map î, ĵ", "Lines stay straight", "Origin fixed"]

    def content(self):
        ax, labels = make_axes([-1, 4, 1], [-1, 4, 1], x_len=4.8, y_len=4.4)
        sq = Polygon(ax.c2p(0, 0), ax.c2p(1, 0), ax.c2p(1, 1), ax.c2p(0, 1),
                     color=BLUE, fill_opacity=0.3, stroke_width=3)
        ihat = vec(ax, 1, 0, GREEN, sw=5)
        jhat = vec(ax, 0, 1, ORANGE, sw=5)
        # transform M = [[2,1],[0,1]]
        para = Polygon(ax.c2p(0, 0), ax.c2p(2, 0), ax.c2p(3, 1), ax.c2p(1, 1),
                       color=PURPLE, fill_opacity=0.3, stroke_width=3)
        ihat2 = vec(ax, 2, 0, GREEN, sw=5)
        jhat2 = vec(ax, 1, 1, ORANGE, sw=5)

        figure = VGroup(ax, labels, sq, ihat, jhat)
        self.fit_main(figure, max_w=6.0, max_h=5.0)
        figure.move_to([-3.0, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(sq),
                            Create(ihat), Create(jhat)])
        mat = Text("M = [[2,1],[0,1]]", font_size=24, color=YELLOW).move_to([3.2, 1.6, 0])
        self.beat(2, anims=[FadeIn(mat)])
        cols = Text("columns →\nwhere î, ĵ land", font_size=22, color=GREY_B).move_to([3.2, 0.7, 0])
        self.beat(3, anims=[FadeIn(cols)])
        self.beat(4, anims=[Transform(sq, para), Transform(ihat, ihat2), Transform(jhat, jhat2)])
        self.beat(5)
        self.beat(6)
        self.finish(VGroup(figure), clear=VGroup(mat, cols))


class DeterminantScene(NarratedScene):
    TITLE = "The Determinant"
    NARRATION = [
        "The determinant tells you how a matrix scales area.",
        "Start with the unit square, whose area is exactly one.",
        "Apply a matrix, and that square becomes a parallelogram.",
        "The determinant is the area of that parallelogram.",
        "For a two-by-two matrix, it equals a-d minus b-c.",
        "For this matrix, three times two minus one times one is five.",
        "So areas are multiplied by five under this transformation.",
        "A negative determinant means space gets flipped over.",
        "det = area scale factor.",
        "Unit square → area |det|.",
        "det = ad − bc.",
        "Negative = orientation flip.",
    ]
    TAKEAWAY = ["det = area scale", "Unit square → |det|", "det = ad − bc", "Negative = flip"]

    def content(self):
        ax, labels = make_axes([-1, 5, 1], [-1, 5, 1], x_len=4.8, y_len=4.4)
        sq = Polygon(ax.c2p(0, 0), ax.c2p(1, 0), ax.c2p(1, 1), ax.c2p(0, 1),
                     color=BLUE, fill_opacity=0.35, stroke_width=3)
        # M = [[3,1],[1,2]] -> i->(3,1), j->(1,2)
        para = Polygon(ax.c2p(0, 0), ax.c2p(3, 1), ax.c2p(4, 3), ax.c2p(1, 2),
                       color=PURPLE, fill_opacity=0.35, stroke_width=3)
        a1 = Text("area = 1", font_size=22, color=BLUE).move_to(ax.c2p(0.5, 0.5))

        figure = VGroup(ax, labels, sq, a1)
        self.fit_main(figure, max_w=6.0, max_h=5.0)
        figure.move_to([-3.0, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(sq), FadeIn(a1)])
        self.beat(2)
        self.beat(3, anims=[Transform(sq, para), FadeOut(a1)])
        det = Text("det = ad − bc", font_size=28, color=YELLOW).move_to([3.2, 1.5, 0])
        self.beat(4, anims=[Write(det)])
        calc = Text("= 3·2 − 1·1 = 5", font_size=26, color=WHITE).move_to([3.2, 0.5, 0])
        self.beat(5, anims=[Write(calc)])
        area = Text("area ×5", font_size=28, color=GREEN).move_to([3.2, -0.5, 0])
        self.beat(6, anims=[FadeIn(area)])
        self.finish(VGroup(figure), clear=VGroup(det, calc, area))
