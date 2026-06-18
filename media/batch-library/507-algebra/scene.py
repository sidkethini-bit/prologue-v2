"""Algebra scenes."""

from __future__ import annotations

import numpy as np
from manim import (
    BLUE,
    DOWN,
    GREEN,
    GREY_B,
    LEFT,
    ORANGE,
    RED,
    RIGHT,
    UP,
    WHITE,
    YELLOW,
    Create,
    Dot,
    FadeIn,
    Line,
    Rectangle,
    SurroundingRectangle,
    Text,
    VGroup,
    Write,
)

from base import MAIN_CENTER, NarratedScene
from helpers import make_axes


class LinearEquationScene(NarratedScene):
    TITLE = "Solving Linear Equations"
    NARRATION = [
        "Solving an equation means finding the value that makes it true.",
        "Take the equation two x plus three equals eleven.",
        "First, subtract three from both sides, leaving two x equals eight.",
        "Then divide both sides by two, so x equals four.",
        "We can box the answer: x equals four.",
        "Check it: two times four plus three really is eleven.",
        "Every step keeps both sides perfectly balanced.",
        "Isolate the variable on one side.",
        "Do the same operation to both sides.",
        "Undo terms with inverse operations.",
        "Check by substituting back in.",
    ]
    TAKEAWAY = ["Isolate the variable", "Balance both sides",
                "Undo with inverses", "Check your answer"]

    def content(self):
        steps = VGroup(
            Text("2x + 3 = 11", font_size=38, color=WHITE),
            Text("2x = 8", font_size=38, color=WHITE),
            Text("x = 4", font_size=40, color=GREEN),
        ).arrange(DOWN, buff=0.6)
        steps.move_to([-2.6, MAIN_CENTER, 0])
        op1 = Text("− 3 both sides", font_size=24, color=YELLOW).next_to(steps[1], RIGHT, buff=0.6)
        op2 = Text("÷ 2 both sides", font_size=24, color=YELLOW).next_to(steps[2], RIGHT, buff=0.6)
        box = SurroundingRectangle(steps[2], color=GREEN, buff=0.15)
        chk = Text("Check: 2(4) + 3 = 11 ✓", font_size=26, color=GREEN).move_to([3.2, -1.6, 0])

        self.beat(1, anims=[Write(steps[0])])
        self.beat(2, anims=[FadeIn(steps[1], shift=DOWN * 0.2), FadeIn(op1)])
        self.beat(3, anims=[FadeIn(steps[2], shift=DOWN * 0.2), FadeIn(op2)])
        self.beat(4, anims=[Create(box)])
        self.beat(5, anims=[FadeIn(chk)])
        self.finish(VGroup(steps, box), clear=VGroup(op1, op2, chk))


class QuadraticFormulaScene(NarratedScene):
    TITLE = "The Quadratic Formula"
    NARRATION = [
        "The quadratic formula finds the roots of any quadratic equation.",
        "Here is the parabola y equals x squared minus two x minus three.",
        "Its roots are where the curve crosses the x-axis.",
        "The formula gives x equals minus b plus or minus the root of b squared minus four a c, over two a.",
        "For this curve, a is one, b is minus two, and c is minus three.",
        "The part under the root, the discriminant, is four plus twelve, which is sixteen.",
        "So x equals two plus or minus four, over two — giving three or minus one.",
        "Those match exactly where the parabola meets the axis.",
        "x = (−b ± √(b²−4ac)) / 2a.",
        "Roots are the x-intercepts.",
        "b²−4ac is the discriminant.",
        "The ± sign produces two roots.",
    ]
    TAKEAWAY = ["x=(−b±√(b²−4ac))/2a", "Roots = x-intercepts",
                "Discriminant b²−4ac", "± gives two roots"]

    def content(self):
        ax, labels = make_axes([-3, 5, 1], [-5, 6, 2], x_len=5.2, y_len=4.6)
        curve = ax.plot(lambda x: x**2 - 2 * x - 3, x_range=[-2.2, 4.2], color=BLUE)
        r1 = Dot(ax.c2p(-1, 0), color=ORANGE)
        r2 = Dot(ax.c2p(3, 0), color=ORANGE)
        r1l = Text("(−1, 0)", font_size=18, color=ORANGE).next_to(r1, DOWN, buff=0.12)
        r2l = Text("(3, 0)", font_size=18, color=ORANGE).next_to(r2, DOWN, buff=0.12)
        figure = VGroup(ax, labels, curve, r1, r2, r1l, r2l)
        self.fit_main(figure, max_w=6.4, max_h=5.0)
        figure.move_to([-3.1, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(curve)])
        self.beat(2, anims=[FadeIn(VGroup(r1, r2, r1l, r2l))])
        f = Text("x = (−b ± √(b²−4ac)) / 2a", font_size=24, color=YELLOW).move_to([3.0, 1.9, 0])
        self.beat(3, anims=[Write(f)])
        coef = Text("a=1, b=−2, c=−3", font_size=26, color=WHITE).move_to([3.2, 1.0, 0])
        self.beat(4, anims=[FadeIn(coef)])
        disc = Text("b²−4ac = 4+12 = 16", font_size=24, color=WHITE).move_to([3.2, 0.1, 0])
        self.beat(5, anims=[Write(disc)])
        sol = Text("x = (2 ± 4)/2 = 3 or −1", font_size=24, color=GREEN).move_to([3.2, -0.8, 0])
        self.beat(6, anims=[Write(sol), r1.animate.scale(1.5), r2.animate.scale(1.5)])
        self.finish(figure, clear=VGroup(f, coef, disc, sol))


class CompletingSquareScene(NarratedScene):
    TITLE = "Completing the Square"
    NARRATION = [
        "Completing the square turns a quadratic into a perfect square plus a constant.",
        "Start with x squared plus six x plus five.",
        "Picture x squared plus six x as a square that's missing a corner.",
        "Take half of six to get three, and square it to get nine.",
        "Add and subtract nine: now x squared plus six x plus nine is a perfect square.",
        "That perfect square is x plus three, all squared.",
        "What's left over is five minus nine, which is minus four.",
        "So the expression becomes x plus three squared, minus four.",
        "Halve the middle coefficient.",
        "Square it, then add and subtract.",
        "Group the perfect square.",
        "You reach vertex form.",
    ]
    TAKEAWAY = ["Half the b, then square", "Add and subtract it",
                "Group (x+3)²", "Reveals vertex form"]

    def _tiles(self):
        xs, ts = 2.0, 1.1
        x2 = Rectangle(width=xs, height=xs, color=BLUE, fill_opacity=0.4, stroke_width=2)
        x2.move_to([-ts / 2, ts / 2, 0])
        tr = Rectangle(width=ts, height=xs, color=GREEN, fill_opacity=0.4, stroke_width=2)
        tr.move_to([xs / 2 + 0 * ts, ts / 2, 0])
        bl = Rectangle(width=xs, height=ts, color=GREEN, fill_opacity=0.4, stroke_width=2)
        bl.move_to([-ts / 2, -xs / 2 - 0 * ts + ts - ts, 0])
        # simpler explicit placement
        x2.move_to([0, 0, 0])
        tr.next_to(x2, RIGHT, buff=0)
        bl.next_to(x2, DOWN, buff=0)
        corner = Rectangle(width=ts, height=ts, color=YELLOW, fill_opacity=0.4, stroke_width=2)
        corner.move_to([tr.get_center()[0], bl.get_center()[1], 0])
        lx2 = Text("x²", font_size=24, color=WHITE).move_to(x2)
        ltr = Text("3x", font_size=20, color=WHITE).move_to(tr)
        lbl = Text("3x", font_size=20, color=WHITE).move_to(bl)
        lc = Text("9", font_size=20, color=WHITE).move_to(corner)
        return VGroup(x2, tr, bl, corner, lx2, ltr, lbl, lc), corner, lc

    def content(self):
        tiles, corner, lc = self._tiles()
        base = VGroup(*[m for m in tiles])  # x2, tr, bl present; corner added later
        figure = tiles
        self.fit_main(figure, max_w=5.4, max_h=4.6)
        figure.move_to([-3.2, MAIN_CENTER, 0])

        e0 = Text("x² + 6x + 5", font_size=34, color=WHITE).move_to([3.0, 2.0, 0])
        self.beat(1, anims=[FadeIn(e0)])
        # show x², 3x, 3x (without corner/9 yet)
        self.beat(2, anims=[Create(VGroup(tiles[0], tiles[1], tiles[2],
                                          tiles[4], tiles[5], tiles[6]))])
        half = Text("half of 6 = 3,  3² = 9", font_size=26, color=YELLOW).move_to([3.0, 1.0, 0])
        self.beat(3, anims=[Write(half)])
        e1 = Text("x² + 6x + 9 − 9 + 5", font_size=28, color=WHITE).move_to([3.0, 0.1, 0])
        self.beat(4, anims=[FadeIn(corner), FadeIn(lc), FadeIn(e1)])
        e2 = Text("(x + 3)²", font_size=30, color=GREEN).move_to([3.0, -0.8, 0])
        self.beat(5, anims=[Write(e2), figure.animate.set_stroke(GREEN, width=3)])
        e3 = Text("(x + 3)² − 4", font_size=34, color=GREEN).move_to([3.0, -1.7, 0])
        self.beat(6, anims=[Write(e3)])
        self.finish(figure, clear=VGroup(e0, half, e1, e2, e3))


class DifferenceOfSquaresScene(NarratedScene):
    TITLE = "Difference of Squares"
    NARRATION = [
        "A difference of two squares factors in a beautifully simple way.",
        "Think of a big square with area a squared.",
        "Now cut away a smaller square with area b squared from one corner.",
        "The L-shaped piece that remains can be rearranged into a rectangle.",
        "That rectangle has width a plus b and height a minus b.",
        "So a squared minus b squared equals a plus b times a minus b.",
        "For example, seven squared minus three squared.",
        "That's ten times four, which equals forty.",
        "a² − b² = (a+b)(a−b).",
        "It's two squares' difference.",
        "It factors in one step.",
        "e.g. 7²−3² = 40.",
    ]
    TAKEAWAY = ["a²−b² = (a+b)(a−b)", "Difference of two squares",
                "Factors in one step", "7²−3² = 40"]

    def content(self):
        big = Rectangle(width=2.6, height=2.6, color=BLUE, fill_opacity=0.3, stroke_width=3)
        small = Rectangle(width=1.0, height=1.0, color=RED, fill_opacity=0.5, stroke_width=3)
        small.move_to(big.get_corner(UP + RIGHT) + np.array([-0.5, -0.5, 0]))
        la = Text("a² ", font_size=26, color=WHITE).move_to(big.get_center() + [-0.5, -0.5, 0])
        lb = Text("b²", font_size=20, color=WHITE).move_to(small)
        left = VGroup(big, small, la, lb).move_to([-3.2, MAIN_CENTER, 0])

        rect = Rectangle(width=3.0, height=1.3, color=GREEN, fill_opacity=0.25, stroke_width=3)
        w = Text("a + b", font_size=22, color=WHITE).next_to(rect, DOWN, buff=0.12)
        h = Text("a − b", font_size=22, color=WHITE).next_to(rect, LEFT, buff=0.12)
        rightfig = VGroup(rect, w, h).move_to([3.0, 0.3, 0])

        self.beat(1, anims=[Create(big), FadeIn(la)])
        self.beat(2, anims=[Create(small), FadeIn(lb)])
        self.beat(3)
        self.beat(4, anims=[Create(rect), FadeIn(VGroup(w, h))])
        f = Text("a² − b² = (a+b)(a−b)", font_size=30, color=YELLOW).move_to([3.0, 2.0, 0])
        self.beat(5, anims=[Write(f)])
        ex = Text("7² − 3² = (10)(4)", font_size=28, color=WHITE).move_to([3.0, -1.2, 0])
        comp = Text("= 40", font_size=30, color=GREEN).next_to(ex, DOWN, buff=0.3)
        self.beat(6, anims=[FadeIn(ex), Write(comp)])
        self.finish(VGroup(left, rightfig), clear=VGroup(f, ex, comp))


class SystemsScene(NarratedScene):
    TITLE = "Systems of Equations"
    NARRATION = [
        "A system of equations asks for values that satisfy two equations at once.",
        "Graph the first line, y equals x plus one.",
        "Now graph the second, y equals minus x plus five.",
        "The solution is the single point where the two lines cross.",
        "Here they meet at the point two, three.",
        "Check: three equals two plus one, and three equals minus two plus five.",
        "That one point makes both equations true at the same time.",
        "Solution = the intersection point.",
        "Both equations hold there.",
        "Here the answer is (2, 3).",
        "Parallel lines would have no solution.",
    ]
    TAKEAWAY = ["Solution = intersection", "Both equations true",
                "Here it's (2, 3)", "Parallel → no solution"]

    def content(self):
        ax, labels = make_axes([0, 7, 1], [0, 7, 1], x_len=5.0, y_len=4.6)
        l1 = ax.plot(lambda x: x + 1, x_range=[0, 5.8], color=BLUE)
        l2 = ax.plot(lambda x: -x + 5, x_range=[0, 5], color=ORANGE)
        l1l = Text("y = x + 1", font_size=20, color=BLUE).next_to(ax.c2p(4.6, 5.6), RIGHT, buff=0.05)
        l2l = Text("y = −x + 5", font_size=20, color=ORANGE).next_to(ax.c2p(0.2, 5), UP, buff=0.05)
        p = Dot(ax.c2p(2, 3), color=GREEN, radius=0.09)
        pl = Text("(2, 3)", font_size=20, color=GREEN).next_to(p, UP + RIGHT, buff=0.08)
        figure = VGroup(ax, labels, l1, l2, l1l, l2l, p, pl)
        self.fit_main(figure, max_w=6.4, max_h=5.0)
        figure.move_to([-3.1, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(l1), FadeIn(l1l)])
        self.beat(2, anims=[Create(l2), FadeIn(l2l)])
        self.beat(3)
        self.beat(4, anims=[FadeIn(p, scale=0.4), FadeIn(pl)])
        chk = VGroup(
            Text("3 = 2 + 1 ✓", font_size=26, color=GREEN),
            Text("3 = −2 + 5 ✓", font_size=26, color=GREEN),
        ).arrange(DOWN, buff=0.4).move_to([3.2, 0.4, 0])
        self.beat(5, anims=[Write(chk), p.animate.scale(1.4)])
        self.finish(figure, clear=chk)


class SlopeInterceptScene(NarratedScene):
    TITLE = "Slope-Intercept Form"
    NARRATION = [
        "Every straight line can be written as y equals m x plus b.",
        "Here is the line y equals one half x plus one.",
        "The constant b is where the line crosses the y-axis.",
        "Here b is one, so the line passes through zero, one.",
        "The slope m tells you how steep the line is: rise over run.",
        "Moving two to the right, the line rises one, so the slope is one half.",
        "Put together, that gives y equals one half x plus one.",
        "y = m x + b.",
        "m is the slope, rise over run.",
        "b is the y-intercept.",
        "A steeper line means a bigger m.",
    ]
    TAKEAWAY = ["y = mx + b", "m = rise / run", "b = y-intercept", "Steeper → bigger m"]

    def content(self):
        ax, labels = make_axes([-1, 6, 1], [-1, 5, 1], x_len=5.2, y_len=4.2)
        line = ax.plot(lambda x: 0.5 * x + 1, x_range=[-0.5, 5.5], color=BLUE)
        b = Dot(ax.c2p(0, 1), color=GREEN, radius=0.09)
        bl = Text("b = 1", font_size=20, color=GREEN).next_to(b, LEFT, buff=0.12)
        run = Line(ax.c2p(2, 2), ax.c2p(4, 2), color=YELLOW, stroke_width=3)
        rise = Line(ax.c2p(4, 2), ax.c2p(4, 3), color=ORANGE, stroke_width=3)
        runl = Text("run 2", font_size=18, color=YELLOW).next_to(run, DOWN, buff=0.1)
        risel = Text("rise 1", font_size=18, color=ORANGE).next_to(rise, RIGHT, buff=0.1)
        figure = VGroup(ax, labels, line, b, bl, run, rise, runl, risel)
        self.fit_main(figure, max_w=6.4, max_h=5.0)
        figure.move_to([-3.1, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(line)])
        self.beat(2, anims=[FadeIn(b, scale=0.4), FadeIn(bl)])
        self.beat(3, anims=[b.animate.scale(1.4)])
        self.beat(4, anims=[Create(run), Create(rise), FadeIn(VGroup(runl, risel))])
        m = Text("m = rise/run = 1/2", font_size=26, color=YELLOW).move_to([3.2, 0.8, 0])
        eq = Text("y = ½x + 1", font_size=34, color=GREEN).move_to([3.2, -0.4, 0])
        self.beat(5, anims=[Write(m), FadeIn(eq, shift=DOWN * 0.2)])
        self.finish(figure, clear=VGroup(m, eq))


class ExponentRulesScene(NarratedScene):
    TITLE = "The Laws of Exponents"
    NARRATION = [
        "Exponents are a shorthand for repeated multiplication.",
        "Two cubed means two times two times two, which is eight.",
        "Multiply powers of the same base and you add the exponents.",
        "Divide them, and you subtract the exponents instead.",
        "Raise a power to another power, and the exponents multiply.",
        "And anything raised to the zero power equals one.",
        "These four laws handle almost every exponent problem.",
        "aᵐ · aⁿ = aᵐ⁺ⁿ.",
        "aᵐ ÷ aⁿ = aᵐ⁻ⁿ.",
        "(aᵐ)ⁿ = aᵐⁿ.",
        "a⁰ = 1.",
    ]
    TAKEAWAY = ["aᵐ·aⁿ = aᵐ⁺ⁿ", "aᵐ/aⁿ = aᵐ⁻ⁿ", "(aᵐ)ⁿ = aᵐⁿ", "a⁰ = 1"]

    def content(self):
        dots = VGroup(*[Dot(radius=0.12, color=BLUE) for _ in range(8)])
        dots.arrange_in_grid(rows=2, cols=4, buff=0.3)
        dlab = Text("2³ = 8", font_size=30, color=WHITE).next_to(dots, DOWN, buff=0.4)
        left = VGroup(dots, dlab).move_to([-3.2, MAIN_CENTER, 0])

        rules = VGroup(
            Text("aᵐ · aⁿ = aᵐ⁺ⁿ", font_size=30, color=YELLOW),
            Text("aᵐ / aⁿ = aᵐ⁻ⁿ", font_size=30, color=WHITE),
            Text("(aᵐ)ⁿ = aᵐⁿ", font_size=30, color=WHITE),
            Text("a⁰ = 1", font_size=30, color=GREEN),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([3.0, MAIN_CENTER, 0])
        ex = Text("2² · 2³ = 2⁵", font_size=22, color=GREY_B).next_to(rules[0], RIGHT, buff=0.35)

        self.beat(1, anims=[Create(dots), Write(dlab)])
        self.beat(2, anims=[Write(rules[0]), FadeIn(ex)])
        self.beat(3, anims=[Write(rules[1])])
        self.beat(4, anims=[Write(rules[2])])
        self.beat(5, anims=[Write(rules[3])])
        self.finish(left, clear=VGroup(rules, ex))


class SequencesScene(NarratedScene):
    TITLE = "Arithmetic vs Geometric"
    NARRATION = [
        "Two kinds of sequences show up everywhere in math.",
        "An arithmetic sequence adds the same number each step.",
        "Two, five, eight, eleven adds three every time — that's the common difference d.",
        "Its formula is a-n equals a-one plus n minus one times d.",
        "A geometric sequence multiplies by the same number each step.",
        "Two, six, eighteen, fifty-four multiplies by three — the common ratio r.",
        "Its formula is a-n equals a-one times r to the n minus one.",
        "Arithmetic grows in a straight line; geometric explodes exponentially.",
        "Arithmetic: keep adding d.",
        "Geometric: keep multiplying r.",
        "aₙ = a₁ + (n−1)d.",
        "aₙ = a₁ · rⁿ⁻¹.",
    ]
    TAKEAWAY = ["Arithmetic adds d", "Geometric multiplies r",
                "aₙ=a₁+(n−1)d", "aₙ=a₁·rⁿ⁻¹"]

    def content(self):
        arith = Text("2,  5,  8,  11", font_size=34, color=BLUE)
        ad = Text("+3   +3   +3", font_size=22, color=GREY_B).next_to(arith, DOWN, buff=0.15)
        ag = VGroup(arith, ad)
        geo = Text("2,  6,  18,  54", font_size=34, color=ORANGE)
        gd = Text("×3    ×3    ×3", font_size=22, color=GREY_B).next_to(geo, DOWN, buff=0.15)
        gg = VGroup(geo, gd)
        rows = VGroup(ag, gg).arrange(DOWN, buff=1.0).move_to([-2.6, MAIN_CENTER, 0])
        fa = Text("aₙ = a₁ + (n−1)d", font_size=28, color=BLUE).move_to([3.2, 1.6, 0])
        fg = Text("aₙ = a₁ · rⁿ⁻¹", font_size=28, color=ORANGE).move_to([3.2, -1.4, 0])

        self.beat(1, anims=[Write(arith)])
        self.beat(2, anims=[FadeIn(ad)])
        self.beat(3, anims=[Write(fa)])
        self.beat(4, anims=[Write(geo)])
        self.beat(5, anims=[FadeIn(gd)])
        self.beat(6, anims=[Write(fg)])
        self.finish(rows, clear=VGroup(fa, fg))
