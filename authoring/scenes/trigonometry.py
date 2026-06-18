"""Trigonometry scenes."""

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
    RIGHT,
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
    Line,
    Polygon,
    Text,
    VGroup,
    Write,
)

from base import MAIN_CENTER, NarratedScene
from helpers import make_axes


class UnitCircleScene(NarratedScene):
    TITLE = "The Unit Circle"
    NARRATION = [
        "The unit circle turns angles into coordinates using sine and cosine.",
        "Draw a circle of radius one, centered at the origin.",
        "Pick a point on it and draw the radius out to that point.",
        "The angle that radius makes with the x-axis is theta.",
        "The point's horizontal coordinate is the cosine of theta.",
        "Its vertical coordinate is the sine of theta.",
        "So every point on the circle is cosine theta, sine theta.",
        "That is the bridge between angles and coordinates.",
        "Point = (cos θ, sin θ).",
        "x-coordinate is cos θ.",
        "y-coordinate is sin θ.",
        "The radius is always 1.",
    ]
    TAKEAWAY = ["Point = (cos θ, sin θ)", "x = cos θ", "y = sin θ", "Radius = 1"]

    def content(self):
        ax, labels = make_axes([-1.5, 1.5, 1], [-1.5, 1.5, 1], x_len=4.4, y_len=4.4)
        circ = Circle(radius=1, color=BLUE, stroke_width=3).move_to(ax.c2p(0, 0))
        th = np.deg2rad(52)
        px, py = np.cos(th), np.sin(th)
        rad = Line(ax.c2p(0, 0), ax.c2p(px, py), color=YELLOW, stroke_width=4)
        pt = Dot(ax.c2p(px, py), color=WHITE, radius=0.07)
        vline = DashedLine(ax.c2p(px, 0), ax.c2p(px, py), color=GREEN)
        hline = DashedLine(ax.c2p(0, 0), ax.c2p(px, 0), color=ORANGE)
        ang = Angle(Line(ax.c2p(0, 0), ax.c2p(1, 0)), rad, radius=0.4, color=YELLOW)
        thlab = Text("θ", font_size=22, color=YELLOW).move_to(ax.c2p(0.32, 0.16))

        figure = VGroup(ax, labels, circ, rad, pt, vline, hline, ang, thlab)
        self.fit_main(figure, max_w=6.0, max_h=5.0)
        figure.move_to([-3.0, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(circ)])
        self.beat(2, anims=[Create(rad), FadeIn(pt)])
        self.beat(3, anims=[Create(ang), FadeIn(thlab)])
        cos_t = Text("cos θ", font_size=24, color=ORANGE).move_to([3.2, 1.4, 0])
        self.beat(4, anims=[Create(hline), FadeIn(cos_t)])
        sin_t = Text("sin θ", font_size=24, color=GREEN).move_to([3.2, 0.4, 0])
        self.beat(5, anims=[Create(vline), FadeIn(sin_t)])
        coord = Text("(cos θ, sin θ)", font_size=30, color=YELLOW).move_to([3.2, -0.7, 0])
        self.beat(6, anims=[Write(coord)])
        self.finish(figure, clear=VGroup(cos_t, sin_t, coord))


class SohCahToaScene(NarratedScene):
    TITLE = "SOH-CAH-TOA"
    NARRATION = [
        "The three basic trig ratios come from a right triangle.",
        "Here is a right triangle with one acute angle theta.",
        "The longest side, opposite the right angle, is the hypotenuse.",
        "The side directly across from theta is the opposite side.",
        "The remaining side beside theta is the adjacent side.",
        "Sine is opposite over hypotenuse; cosine is adjacent over hypotenuse.",
        "Tangent is opposite over adjacent.",
        "Remember it as SOH-CAH-TOA.",
        "sin θ = Opp / Hyp.",
        "cos θ = Adj / Hyp.",
        "tan θ = Opp / Adj.",
        "Spelled SOH-CAH-TOA.",
    ]
    TAKEAWAY = ["sin = Opp/Hyp", "cos = Adj/Hyp", "tan = Opp/Adj", "SOH-CAH-TOA"]

    def content(self):
        A = np.array([-1.8, -1.2, 0.0])
        B = np.array([1.8, -1.2, 0.0])
        C = np.array([1.8, 1.4, 0.0])
        tri = Polygon(A, B, C, color=WHITE, stroke_width=4)
        ra = Polygon(B, B + [-0.3, 0, 0], B + [-0.3, 0.3, 0], B + [0, 0.3, 0],
                     color=WHITE, stroke_width=2)
        ang = Angle(Line(A, B), Line(A, C), radius=0.5, color=YELLOW)
        thlab = Text("θ", font_size=24, color=YELLOW).next_to(ang, RIGHT, buff=0.05)
        hyp = Text("hyp", font_size=22, color=ORANGE).move_to((A + C) / 2 + [-0.35, 0.3, 0])
        opp = Text("opp", font_size=22, color=GREEN).next_to((B + C) / 2, RIGHT, buff=0.15)
        adj = Text("adj", font_size=22, color=BLUE).next_to((A + B) / 2, DOWN, buff=0.15)

        figure = VGroup(tri, ra, ang, thlab, hyp, opp, adj)
        self.fit_main(figure, max_w=6.2, max_h=4.8)
        figure.move_to([-3.0, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(tri), Create(ang), FadeIn(thlab)])
        self.beat(2, anims=[Create(ra), FadeIn(hyp)])
        self.beat(3, anims=[FadeIn(opp)])
        self.beat(4, anims=[FadeIn(adj)])
        r1 = Text("sin θ = Opp / Hyp", font_size=28, color=GREEN).move_to([3.2, 1.4, 0])
        r2 = Text("cos θ = Adj / Hyp", font_size=28, color=BLUE).move_to([3.2, 0.5, 0])
        self.beat(5, anims=[Write(r1), Write(r2)])
        r3 = Text("tan θ = Opp / Adj", font_size=28, color=YELLOW).move_to([3.2, -0.4, 0])
        self.beat(6, anims=[Write(r3)])
        self.finish(figure, clear=VGroup(r1, r2, r3))


class SineCosineGraphScene(NarratedScene):
    TITLE = "Sine & Cosine Waves"
    NARRATION = [
        "Sine and cosine trace smooth, repeating waves.",
        "First we set up the axes for the graph.",
        "Here is the curve y equals sine x.",
        "It oscillates forever between plus one and minus one; that height is the amplitude.",
        "Hold on that amplitude of one.",
        "Now add cosine: the same shape, shifted left by ninety degrees.",
        "Both patterns repeat exactly every two pi, the period.",
        "Together they describe almost every kind of oscillation.",
        "Their range is from minus one to plus one.",
        "The period is 2π.",
        "Cosine leads sine by 90°.",
        "Both are smooth waves.",
    ]
    TAKEAWAY = ["Range: −1 to 1", "Period = 2π", "cos leads sin by 90°", "Smooth oscillation"]

    def content(self):
        ax, labels = make_axes([0, 2 * PI, PI / 2], [-1.5, 1.5, 1], x_len=6.8, y_len=3.4,
                               x_label="x", y_label="y")
        sine = ax.plot(np.sin, x_range=[0, 2 * PI], color=BLUE)
        cosine = ax.plot(np.cos, x_range=[0, 2 * PI], color=ORANGE)
        slab = Text("y = sin x", font_size=22, color=BLUE).next_to(ax.c2p(PI / 2, 1), UP, buff=0.1)
        clab = Text("y = cos x", font_size=22, color=ORANGE).next_to(ax.c2p(0, 1), UP + RIGHT, buff=0.05)
        amp = DashedLine(ax.c2p(0, 1), ax.c2p(2 * PI, 1), color=GREY_B, stroke_width=1.5)

        figure = VGroup(ax, labels, sine, cosine, slab, clab, amp)
        self.fit_main(figure, max_w=8.0, max_h=4.0)
        figure.move_to([0, MAIN_CENTER + 0.1, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels)])
        self.beat(2, anims=[Create(sine), FadeIn(slab)])
        self.beat(3, anims=[Create(amp)])
        self.beat(4)
        self.beat(5, anims=[Create(cosine), FadeIn(clab)])
        self.beat(6)
        self.finish(figure, clear=VGroup(amp))


class PythIdentityScene(NarratedScene):
    TITLE = "The Pythagorean Identity"
    NARRATION = [
        "One identity ties sine and cosine together forever.",
        "On the unit circle, draw a radius to a point at angle theta.",
        "Its horizontal leg has length cosine theta.",
        "Its vertical leg has length sine theta.",
        "These legs and the radius form a right triangle with hypotenuse one.",
        "By the Pythagorean theorem, cosine squared plus sine squared equals one.",
        "Check theta equals thirty: a half squared plus root-three-over-two squared is one.",
        "It holds for absolutely every angle.",
        "sin²θ + cos²θ = 1.",
        "It comes from the unit circle.",
        "The hypotenuse is 1.",
        "True for every angle θ.",
    ]
    TAKEAWAY = ["sin²θ + cos²θ = 1", "From the unit circle", "Hypotenuse = 1", "Holds for all θ"]

    def content(self):
        ax, labels = make_axes([-1.4, 1.4, 1], [-1.4, 1.4, 1], x_len=4.2, y_len=4.2)
        circ = Circle(radius=1, color=GREY_B, stroke_width=2).move_to(ax.c2p(0, 0))
        th = np.deg2rad(48)
        px, py = np.cos(th), np.sin(th)
        rad = Line(ax.c2p(0, 0), ax.c2p(px, py), color=YELLOW, stroke_width=4)
        cos_leg = Line(ax.c2p(0, 0), ax.c2p(px, 0), color=ORANGE, stroke_width=4)
        sin_leg = Line(ax.c2p(px, 0), ax.c2p(px, py), color=GREEN, stroke_width=4)

        figure = VGroup(ax, labels, circ, rad, cos_leg, sin_leg)
        self.fit_main(figure, max_w=5.6, max_h=5.0)
        figure.move_to([-3.1, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels), Create(circ), Create(rad)])
        cl = Text("cos θ", font_size=22, color=ORANGE).move_to([3.2, 1.5, 0])
        self.beat(2, anims=[Create(cos_leg), FadeIn(cl)])
        sl = Text("sin θ", font_size=22, color=GREEN).move_to([3.2, 0.8, 0])
        self.beat(3, anims=[Create(sin_leg), FadeIn(sl)])
        hyp = Text("hypotenuse = 1", font_size=22, color=YELLOW).move_to([3.2, 0.0, 0])
        self.beat(4, anims=[FadeIn(hyp)])
        idn = Text("sin²θ + cos²θ = 1", font_size=30, color=YELLOW).move_to([3.2, -0.9, 0])
        self.beat(5, anims=[Write(idn)])
        ex = Text("(½)² + (√3/2)² = 1", font_size=24, color=GREEN).move_to([3.2, -1.7, 0])
        self.beat(6, anims=[FadeIn(ex)])
        self.finish(figure, clear=VGroup(cl, sl, hyp, idn, ex))


class RadiansScene(NarratedScene):
    TITLE = "Radians"
    NARRATION = [
        "Radians measure angles using the circle's own radius.",
        "Start with a circle of radius r.",
        "Wrap an arc along the edge whose length equals exactly r.",
        "The angle that arc opens up is defined as one radian.",
        "Going all the way around uses two pi radians, a full 360 degrees.",
        "So half a turn, 180 degrees, equals pi radians.",
        "To convert degrees to radians, multiply by pi over 180.",
        "Radians are the natural language of calculus.",
        "2π radians = 360°.",
        "180° = π radians.",
        "1 radian ≈ 57.3°.",
        "Convert with × π/180.",
    ]
    TAKEAWAY = ["2π rad = 360°", "180° = π rad", "1 rad ≈ 57.3°", "× π/180 to convert"]

    def content(self):
        ax, labels = make_axes([-1.4, 1.4, 1], [-1.4, 1.4, 1], x_len=4.2, y_len=4.2,
                               x_label="", y_label="")
        circ = Circle(radius=1, color=GREY_B, stroke_width=2).move_to(ax.c2p(0, 0))
        r_line = Line(ax.c2p(0, 0), ax.c2p(1, 0), color=YELLOW, stroke_width=4)
        rlab = Text("r", font_size=22, color=YELLOW).next_to(r_line, DOWN, buff=0.08)
        arc = Arc(radius=ax.c2p(1, 0)[0] - ax.c2p(0, 0)[0], start_angle=0, angle=1.0,
                  color=GREEN, stroke_width=5).move_arc_center_to(ax.c2p(0, 0))
        rad2 = Line(ax.c2p(0, 0), ax.c2p(np.cos(1), np.sin(1)), color=GREEN, stroke_width=3)

        figure = VGroup(ax, labels, circ, r_line, rlab, arc, rad2)
        self.fit_main(figure, max_w=5.4, max_h=5.0)
        figure.move_to([-3.1, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), Create(circ)])
        self.beat(2, anims=[Create(r_line), FadeIn(rlab)])
        self.beat(3, anims=[Create(arc)])
        one = Text("arc = r → 1 radian", font_size=24, color=GREEN).move_to([3.2, 1.5, 0])
        self.beat(4, anims=[Create(rad2), FadeIn(one)])
        full = Text("full turn = 2π rad", font_size=26, color=WHITE).move_to([3.2, 0.5, 0])
        self.beat(5, anims=[FadeIn(full)])
        half = Text("180° = π rad", font_size=28, color=YELLOW).move_to([3.2, -0.5, 0])
        self.beat(6, anims=[Write(half)])
        self.finish(figure, clear=VGroup(one, full, half))


class LawOfCosinesScene(NarratedScene):
    TITLE = "The Law of Cosines"
    NARRATION = [
        "The law of cosines extends Pythagoras to any triangle.",
        "Take a triangle with sides a and b and an angle C between them.",
        "The side opposite that angle is c.",
        "The law says c squared equals a squared plus b squared minus two a b cosine C.",
        "That last term is a correction for the angle.",
        "When C is ninety degrees, its cosine is zero and the term vanishes.",
        "You are left with plain Pythagoras: a squared plus b squared.",
        "So Pythagoras is just a special case.",
        "c² = a² + b² − 2ab·cos C.",
        "It works for any triangle.",
        "C = 90° gives a² + b².",
        "Finds a side from an angle.",
    ]
    TAKEAWAY = ["c²=a²+b²−2ab·cosC", "Any triangle", "C=90° → a²+b²", "Side from an angle"]

    def content(self):
        A = np.array([-2.0, -1.1, 0.0])
        B = np.array([2.0, -1.1, 0.0])
        C = np.array([0.4, 1.6, 0.0])
        tri = Polygon(A, B, C, color=WHITE, stroke_width=4)
        la = Text("b", font_size=24, color=BLUE).move_to((A + C) / 2 + [-0.3, 0.1, 0])
        lb = Text("a", font_size=24, color=GREEN).move_to((B + C) / 2 + [0.3, 0.1, 0])
        lc = Text("c", font_size=24, color=ORANGE).move_to((A + B) / 2 + [0, -0.3, 0])
        ang = Angle(Line(C, A), Line(C, B), radius=0.5, color=YELLOW)
        clab = Text("C", font_size=22, color=YELLOW).next_to(ang, DOWN, buff=0.05)

        figure = VGroup(tri, la, lb, lc, ang, clab)
        self.fit_main(figure, max_w=6.0, max_h=4.8)
        figure.move_to([-3.0, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(tri), Create(ang), FadeIn(clab)])
        self.beat(2, anims=[FadeIn(VGroup(la, lb))])
        self.beat(3, anims=[FadeIn(lc)])
        law = Text("c² = a² + b² − 2ab·cos C", font_size=26, color=YELLOW).move_to([3.0, 1.5, 0])
        self.beat(4, anims=[Write(law)])
        corr = Text("correction term →", font_size=20, color=GREY_B).move_to([3.0, 0.6, 0])
        self.beat(5, anims=[FadeIn(corr)])
        special = Text("C=90°: cos C=0\n→ a² + b²", font_size=24, color=GREEN).move_to([3.0, -0.5, 0])
        self.beat(6, anims=[FadeIn(special)])
        self.finish(figure, clear=VGroup(law, corr, special))


class TangentScene(NarratedScene):
    TITLE = "The Tangent Function"
    NARRATION = [
        "The tangent function behaves very differently from sine and cosine.",
        "By definition, tangent is sine divided by cosine.",
        "Here is its graph between minus ninety and ninety degrees.",
        "Wherever cosine equals zero, we divide by zero and tangent blows up.",
        "Those spots become vertical asymptotes the curve never touches.",
        "Between them, tangent climbs from minus infinity to plus infinity.",
        "And it repeats every 180 degrees, not 360.",
        "So tangent has a period of pi and an unlimited range.",
        "tan = sin / cos.",
        "Asymptotes where cos = 0.",
        "Period = π.",
        "Range: all real numbers.",
    ]
    TAKEAWAY = ["tan = sin/cos", "Asymptotes at cos=0", "Period = π", "Range: all reals"]

    def content(self):
        ax, labels = make_axes([-1.4, 1.4, 1], [-4, 4, 2], x_len=5.6, y_len=4.4)
        curve = ax.plot(np.tan, x_range=[-1.3, 1.3, 0.02], color=BLUE)
        asy1 = DashedLine(ax.c2p(-PI / 2 + 0.0, -4), ax.c2p(-PI / 2, 4), color=ORANGE)
        asy2 = DashedLine(ax.c2p(PI / 2, -4), ax.c2p(PI / 2, 4), color=ORANGE)
        # clamp asymptote x to plotted range edges
        asy1 = DashedLine(ax.c2p(-1.5708, -4), ax.c2p(-1.5708, 4), color=ORANGE, stroke_width=2)
        asy2 = DashedLine(ax.c2p(1.5708, -4), ax.c2p(1.5708, 4), color=ORANGE, stroke_width=2)

        figure = VGroup(ax, labels, curve, asy1, asy2)
        self.fit_main(figure, max_w=6.4, max_h=5.0)
        figure.move_to([-3.0, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels)])
        defn = Text("tan = sin / cos", font_size=28, color=YELLOW).move_to([3.2, 1.6, 0])
        self.beat(2, anims=[FadeIn(defn)])
        self.beat(3, anims=[Create(curve)])
        self.beat(4, anims=[Create(asy1), Create(asy2)])
        note = Text("cos = 0 → blows up", font_size=24, color=ORANGE).move_to([3.2, 0.4, 0])
        self.beat(5, anims=[FadeIn(note)])
        per = Text("period = π", font_size=26, color=GREEN).move_to([3.2, -0.6, 0])
        self.beat(6, anims=[FadeIn(per)])
        self.finish(figure, clear=VGroup(defn, note, per))
