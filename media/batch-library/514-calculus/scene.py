"""Calculus scenes."""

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
    Arrow,
    Create,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    Rectangle,
    Text,
    Transform,
    VGroup,
    Write,
)

from base import MAIN_CENTER, NarratedScene
from helpers import make_axes


def tangent(ax, x0, y0, slope, dx=1.3, color=YELLOW):
    p1 = ax.c2p(x0 - dx, y0 - slope * dx)
    p2 = ax.c2p(x0 + dx, y0 + slope * dx)
    return Line(p1, p2, color=color, stroke_width=4)


class LimitScene(NarratedScene):
    TITLE = "The Idea of a Limit"
    NARRATION = [
        "A limit asks where a function is heading, not just where it lands.",
        "This graph is the line y equals x plus one — but with a catch.",
        "At x equals one the function is undefined, leaving a hole at height two.",
        "Watch the value as x creeps toward one from the left.",
        "Now from the right — the points approach the same spot.",
        "Both sides head to height two, so the limit is two.",
        "The limit exists even though the function has a hole there.",
        "So a limit captures where a function is headed, hole or not.",
        "Limit = the value it heads toward.",
        "It can differ from f(x) itself.",
        "Check the left and right sides.",
        "A hole can still have a limit.",
    ]
    TAKEAWAY = ["Limit = where it heads", "May differ from f(x)",
                "Check both sides", "Holes still have limits"]

    def content(self):
        ax, labels = make_axes([-1, 4, 1], [-1, 5, 1], x_len=5.2, y_len=4.4)
        line = ax.plot(lambda x: x + 1, x_range=[-0.6, 3.4], color=BLUE)
        hole = Dot(ax.c2p(1, 2), radius=0.1, color="#0e1117", stroke_color=BLUE, stroke_width=3)
        left_dots = VGroup(*[Dot(ax.c2p(x, x + 1), radius=0.06, color=GREEN)
                             for x in (0.2, 0.6, 0.85)])
        right_dots = VGroup(*[Dot(ax.c2p(x, x + 1), radius=0.06, color=ORANGE)
                              for x in (1.8, 1.4, 1.15)])
        target = Dot(ax.c2p(1, 2), radius=0.07, color=YELLOW)
        tlab = Text("limit = 2", font_size=24, color=YELLOW).next_to(target, RIGHT, buff=0.3)

        figure = VGroup(ax, labels, line, hole, left_dots, right_dots, target, tlab)
        self.fit_main(figure, max_w=6.6, max_h=5.0)
        figure.move_to([-2.9, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(line)])
        self.beat(2, anims=[FadeIn(hole, scale=0.5)])
        self.beat(3, anims=[FadeIn(left_dots, lag_ratio=0.4)])
        self.beat(4, anims=[FadeIn(right_dots, lag_ratio=0.4)])
        self.beat(5, anims=[FadeIn(target, scale=0.5), Write(tlab)])
        self.beat(6, anims=[hole.animate.set_stroke(YELLOW)])
        self.finish(figure, clear=VGroup())


class DerivativeScene(NarratedScene):
    TITLE = "Derivative as a Slope"
    NARRATION = [
        "The derivative measures how steep a curve is at a single point.",
        "Here is the parabola y equals x squared.",
        "Pick the point P where x equals one, at height one.",
        "Draw a secant line through P and a second point further along.",
        "Now slide that second point toward P, shrinking the gap.",
        "In the limit, the secant becomes the tangent line at P.",
        "Its slope here is two, so the derivative at x equals one is two.",
        "In short, the derivative is the slope of the tangent line.",
        "Derivative = slope at a point.",
        "Tangent = limit of secant lines.",
        "For x², the slope at 1 is 2.",
        "It's the steepness of the curve.",
    ]
    TAKEAWAY = ["Derivative = slope", "Tangent = secant limit",
                "f'(1) = 2 for x²", "Steepness of a curve"]

    def content(self):
        ax, labels = make_axes([-1, 3, 1], [-1, 6, 1], x_len=5.0, y_len=4.6)
        curve = ax.plot(lambda x: x**2, x_range=[-1, 2.45], color=BLUE)
        P = Dot(ax.c2p(1, 1), color=GREEN, radius=0.09)
        Pl = Text("P", font_size=22, color=GREEN).next_to(P, LEFT, buff=0.12)
        Q = Dot(ax.c2p(2.2, 2.2**2), color=ORANGE, radius=0.08)
        sec_slope = (2.2**2 - 1) / (2.2 - 1)
        secant = tangent(ax, 1, 1, sec_slope, dx=1.6, color=GREY_B)
        tan = tangent(ax, 1, 1, 2.0, dx=1.4, color=YELLOW)

        figure = VGroup(ax, labels, curve, P, Pl, Q, secant)
        self.fit_main(figure, max_w=6.2, max_h=5.0)
        figure.move_to([-3.0, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(curve)])
        self.beat(2, anims=[FadeIn(P, scale=0.5), FadeIn(Pl)])
        self.beat(3, anims=[FadeIn(Q, scale=0.5), Create(secant)])
        self.beat(4, anims=[Q.animate.move_to(ax.c2p(1.35, 1.35**2))])
        self.beat(5, anims=[Transform(secant, tan), FadeOut(Q)])
        slope = Text("slope = 2 = f'(1)", font_size=28, color=YELLOW).move_to([3.2, 1.0, 0])
        self.beat(6, anims=[Write(slope)])
        self.finish(figure, clear=slope)


class PowerRuleScene(NarratedScene):
    TITLE = "The Power Rule"
    NARRATION = [
        "The power rule is the fastest way to differentiate powers of x.",
        "The rule: the derivative of x to the n is n times x to the n minus one.",
        "In words: bring the exponent down in front, then lower it by one.",
        "So the derivative of x cubed is three x squared.",
        "And the derivative of x squared is two x.",
        "A plain x has derivative one.",
        "And any constant has derivative zero.",
        "So a couple of quick moves differentiate any power.",
        "d/dx xⁿ = n·xⁿ⁻¹.",
        "Bring the power to the front.",
        "Subtract one from the exponent.",
        "Constant → 0.",
    ]
    TAKEAWAY = ["d/dx xⁿ = n·xⁿ⁻¹", "Power drops to front",
                "Subtract one from power", "Constant → 0"]

    def content(self):
        rule = Text("d/dx xⁿ = n · xⁿ⁻¹", font_size=38, color=YELLOW)
        rule.move_to([-2.8, 1.6, 0])
        arrow = Text("exponent ↓ to front", font_size=22, color=GREY_B).next_to(rule, DOWN, buff=0.4)
        left = VGroup(rule, arrow)

        ex = VGroup(
            Text("x³  →  3x²", font_size=32, color=WHITE),
            Text("x²  →  2x", font_size=32, color=WHITE),
            Text("x   →  1", font_size=32, color=WHITE),
            Text("7   →  0", font_size=32, color=GREEN),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([2.8, -0.2, 0])

        self.beat(1, anims=[Write(rule)])
        self.beat(2, anims=[FadeIn(arrow)])
        self.beat(3, anims=[FadeIn(ex[0], shift=RIGHT * 0.2)])
        self.beat(4, anims=[FadeIn(ex[1], shift=RIGHT * 0.2)])
        self.beat(5, anims=[FadeIn(ex[2], shift=RIGHT * 0.2)])
        self.beat(6, anims=[FadeIn(ex[3], shift=RIGHT * 0.2)])
        self.finish(VGroup(left), clear=ex)


class RiemannScene(NarratedScene):
    TITLE = "Area Under a Curve"
    NARRATION = [
        "Integration measures the area trapped under a curve.",
        "Here is a smooth curve over an interval on the x-axis.",
        "We want the shaded area beneath it.",
        "Start by approximating with a few rectangles.",
        "Coarse rectangles clearly miss slivers of the true area.",
        "Use many thin rectangles and the fit gets dramatically better.",
        "As the number grows without bound, they fill the region exactly.",
        "So the integral is the exact area those rectangles approach.",
        "Area ≈ sum of rectangles.",
        "More rectangles, less error.",
        "The limit is the exact area.",
        "That exact value is the integral.",
    ]
    TAKEAWAY = ["Area ≈ Σ rectangles", "More rectangles → better",
                "Limit = exact area", "That is the integral"]

    def content(self):
        ax, labels = make_axes([0, 4, 1], [0, 5, 1], x_len=5.4, y_len=4.4)
        f = lambda x: 0.35 * x**2 + 0.4
        curve = ax.plot(f, x_range=[0, 3.4], color=BLUE)
        coarse = ax.get_riemann_rectangles(curve, x_range=[0, 3.2], dx=0.8,
                                           input_sample_type="left", stroke_width=0.5,
                                           stroke_color=WHITE, fill_opacity=0.6, color=[GREEN, ORANGE])
        fine = ax.get_riemann_rectangles(curve, x_range=[0, 3.2], dx=0.2,
                                         input_sample_type="left", stroke_width=0.2,
                                         stroke_color=WHITE, fill_opacity=0.6, color=[GREEN, ORANGE])

        figure = VGroup(ax, labels, curve)
        self.fit_main(figure, max_w=6.6, max_h=5.0)
        figure.move_to([-2.9, MAIN_CENTER, 0])
        coarse.move_to(figure.get_center() + (coarse.get_center() - VGroup(ax, labels, curve).get_center()) * 0)

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(curve)])
        self.beat(2)
        self.beat(3)
        self.beat(4, anims=[FadeIn(coarse)])
        self.beat(5)
        self.beat(6, anims=[Transform(coarse, fine)])
        self.finish(VGroup(figure, coarse), clear=VGroup())


class FTCScene(NarratedScene):
    TITLE = "Fundamental Theorem"
    NARRATION = [
        "The Fundamental Theorem of Calculus ties together its two halves.",
        "Take a function f and the area underneath it.",
        "Define A of x as the area accumulated from the start up to x.",
        "Now nudge x forward by a tiny step, d x.",
        "The thin new sliver of area is about f of x times d x.",
        "So the rate at which area grows is exactly f of x.",
        "That means the derivative of the area function equals f: A prime equals f.",
        "So accumulating area and taking slopes are opposite operations.",
        "Differentiation and integration are inverses.",
        "A(x) is the running area.",
        "A'(x) = f(x).",
        "It links slopes and areas.",
    ]
    TAKEAWAY = ["Derivative & integral inverse", "A(x) = area so far",
                "A'(x) = f(x)", "Unites both halves"]

    def content(self):
        ax, labels = make_axes([0, 5, 1], [0, 4, 1], x_len=5.6, y_len=4.0)
        f = lambda x: 0.5 * x + 0.6
        curve = ax.plot(f, x_range=[0, 4.4], color=BLUE)
        area = ax.get_area(curve, x_range=[0, 3], color=GREEN, opacity=0.45)
        sliver = ax.get_area(curve, x_range=[3, 3.4], color=ORANGE, opacity=0.85)
        dxl = Text("dx", font_size=18, color=ORANGE).next_to(ax.c2p(3.2, 0), DOWN, buff=0.1)

        figure = VGroup(ax, labels, curve)
        self.fit_main(figure, max_w=6.4, max_h=4.8)
        figure.move_to([-2.9, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(curve)])
        self.beat(2, anims=[FadeIn(area)])
        ax_lbl = Text("A(x) = area", font_size=24, color=GREEN).move_to([3.2, 1.6, 0])
        self.beat(3, anims=[FadeIn(ax_lbl)])
        self.beat(4, anims=[FadeIn(sliver), FadeIn(dxl)])
        sl = Text("sliver ≈ f(x)·dx", font_size=24, color=ORANGE).move_to([3.2, 0.5, 0])
        self.beat(5, anims=[FadeIn(sl)])
        res = Text("A'(x) = f(x)", font_size=32, color=YELLOW).move_to([3.2, -0.6, 0])
        self.beat(6, anims=[Write(res)])
        self.finish(VGroup(figure, area, sliver, dxl), clear=VGroup(ax_lbl, sl, res))


class ProductRuleScene(NarratedScene):
    TITLE = "The Product Rule"
    NARRATION = [
        "The product rule differentiates two functions multiplied together.",
        "Picture a rectangle whose sides are f and g, so its area is f times g.",
        "Let each side grow by a tiny amount.",
        "Two new strips of area appear: one is f times the change in g.",
        "The other is g times the change in f.",
        "Adding those strips and dividing by dx gives the rule.",
        "So the derivative of f g equals f prime g plus f g prime.",
        "So two strips of new area combine into the whole rule.",
        "(fg)' = f'g + fg'.",
        "Think of a growing rectangle.",
        "Two strips of new area.",
        "It is not simply f'·g'.",
    ]
    TAKEAWAY = ["(fg)' = f'g + fg'", "Growing-rectangle picture",
                "Two new area strips", "Not just f'·g'"]

    def content(self):
        g0, f0 = 2.0, 1.6
        dg, df = 0.55, 0.5
        rect = Rectangle(width=g0, height=f0, color=BLUE, fill_opacity=0.35, stroke_width=2)
        rect.move_to([0, 0, 0])
        strip_r = Rectangle(width=dg, height=f0, color=GREEN, fill_opacity=0.6, stroke_width=1)
        strip_r.next_to(rect, RIGHT, buff=0)
        strip_t = Rectangle(width=g0, height=df, color=ORANGE, fill_opacity=0.6, stroke_width=1)
        strip_t.next_to(rect, UP, buff=0)
        lf = Text("f", font_size=22, color=WHITE).next_to(rect, LEFT, buff=0.15)
        lg = Text("g", font_size=22, color=WHITE).next_to(rect, DOWN, buff=0.15)
        lr = Text("f·dg", font_size=18, color=GREEN).next_to(strip_r, RIGHT, buff=0.1)
        lt = Text("g·df", font_size=18, color=ORANGE).next_to(strip_t, UP, buff=0.1)
        figure = VGroup(rect, lf, lg).move_to([-3.0, MAIN_CENTER, 0])
        strips = VGroup(strip_r, strip_t, lr, lt)

        self.beat(1)
        self.beat(2, anims=[Create(rect), FadeIn(VGroup(lf, lg))])
        self.beat(3)
        self.beat(4, anims=[FadeIn(strip_r), FadeIn(lr)])
        self.beat(5, anims=[FadeIn(strip_t), FadeIn(lt)])
        rule = Text("(fg)' = f'g + fg'", font_size=34, color=YELLOW).move_to([3.0, 0.4, 0])
        self.beat(6, anims=[Write(rule)])
        self.finish(VGroup(figure, strips), clear=rule)


class ChainRuleScene(NarratedScene):
    TITLE = "The Chain Rule"
    NARRATION = [
        "The chain rule handles a function nested inside another function.",
        "Think of rates of change multiplying along a chain.",
        "Suppose g changes three times as fast as x.",
        "And f changes two times as fast as g.",
        "Then f changes two times three, or six times as fast as x.",
        "The rates simply multiply together.",
        "So the derivative of f of g of x is f prime of g, times g prime of x.",
        "So you work outside-in, multiplying the rates together.",
        "Differentiate the outer function.",
        "Multiply by the inner derivative.",
        "Rates multiply along the chain.",
        "f'(g(x)) · g'(x).",
    ]
    TAKEAWAY = ["Outer' × inner'", "Rates multiply",
                "f'(g(x))·g'(x)", "Work outside-in"]

    def content(self):
        x = Text("x", font_size=34, color=WHITE)
        g = Text("g", font_size=34, color=BLUE)
        f = Text("f", font_size=34, color=ORANGE)
        nodes = VGroup(x, g, f).arrange(RIGHT, buff=2.0).move_to([0, 0.4, 0])
        a1 = Arrow(x.get_right(), g.get_left(), buff=0.2, color=GREY_B)
        a2 = Arrow(g.get_right(), f.get_left(), buff=0.2, color=GREY_B)
        r1 = Text("×3", font_size=24, color=BLUE).next_to(a1, UP, buff=0.1)
        r2 = Text("×2", font_size=24, color=ORANGE).next_to(a2, UP, buff=0.1)
        total = Text("×6 overall", font_size=26, color=GREEN).next_to(nodes, DOWN, buff=0.8)
        figure = VGroup(nodes, a1, a2, r1, r2)
        figure.move_to([0, MAIN_CENTER + 0.3, 0])
        total.next_to(figure, DOWN, buff=0.7)

        self.beat(1, anims=[FadeIn(nodes)])
        self.beat(2, anims=[Create(VGroup(a1, a2))])
        self.beat(3, anims=[FadeIn(r1)])
        self.beat(4, anims=[FadeIn(r2)])
        self.beat(5, anims=[FadeIn(total, shift=DOWN * 0.2)])
        rule = Text("(f∘g)' = f'(g(x))·g'(x)", font_size=30, color=YELLOW)
        rule.next_to(total, DOWN, buff=0.5)
        self.beat(6, anims=[Write(rule)])
        self.finish(VGroup(figure, total, rule), clear=VGroup())


class ExpGrowthScene(NarratedScene):
    TITLE = "The Derivative of eˣ"
    NARRATION = [
        "The exponential function e to the x has a magical property.",
        "Here is its graph, curving upward ever more steeply.",
        "At every point, the height of the curve is some positive value.",
        "Remarkably, the slope of the curve equals that very height.",
        "Where the curve is at height one, its slope is also one.",
        "Where it is taller, it is correspondingly steeper.",
        "That is why the derivative of e to the x is e to the x itself.",
        "So e to the x is the rare function that equals its own slope.",
        "d/dx eˣ = eˣ.",
        "Slope always equals height.",
        "e ≈ 2.718.",
        "It models natural growth.",
    ]
    TAKEAWAY = ["d/dx eˣ = eˣ", "Slope equals height",
                "e ≈ 2.718", "Models natural growth"]

    def content(self):
        ax, labels = make_axes([-2, 2, 1], [0, 6, 1], x_len=5.4, y_len=4.4)
        curve = ax.plot(lambda x: np.exp(x), x_range=[-2, 1.75], color=BLUE)
        P = Dot(ax.c2p(0, 1), color=GREEN, radius=0.09)
        tan = tangent(ax, 0, 1, 1.0, dx=1.2, color=YELLOW)
        Pl = Text("height 1, slope 1", font_size=20, color=GREEN).next_to(P, UP + RIGHT, buff=0.1)

        figure = VGroup(ax, labels, curve)
        self.fit_main(figure, max_w=6.4, max_h=5.0)
        figure.move_to([-2.9, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(curve)])
        self.beat(2)
        self.beat(3, anims=[FadeIn(P, scale=0.5)])
        self.beat(4, anims=[Create(tan)])
        self.beat(5, anims=[FadeIn(Pl)])
        self.beat(6)
        res = Text("d/dx eˣ = eˣ", font_size=34, color=YELLOW).move_to([3.2, 0.6, 0])
        self.finish(VGroup(figure, P, tan, Pl), clear=VGroup())
