"""Number theory scenes."""

from __future__ import annotations

import numpy as np
from manim import (
    BLUE,
    DOWN,
    GREEN,
    GREY_B,
    GREY_D,
    LEFT,
    ORANGE,
    RIGHT,
    UP,
    WHITE,
    YELLOW,
    Circle,
    Create,
    Dot,
    FadeIn,
    Line,
    Square,
    Text,
    VGroup,
    Write,
)

from base import MAIN_CENTER, NarratedScene


def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n**0.5) + 1):
        if n % d == 0:
            return False
    return True


class PrimesScene(NarratedScene):
    TITLE = "Prime Numbers"
    NARRATION = [
        "Prime numbers are the atoms of arithmetic.",
        "A prime has exactly two divisors: one and itself.",
        "Here are the whole numbers from two up to thirty-one.",
        "Highlight the primes: two, three, five, seven, and so on.",
        "The rest are composite, built by multiplying smaller numbers.",
        "For instance, six is two times three, and nine is three times three.",
        "The sieve method finds primes by crossing out every multiple.",
        "What survives are the indivisible primes.",
        "Prime = exactly two divisors.",
        "2, 3, 5, 7, 11, 13...",
        "Composites are products.",
        "The sieve removes multiples.",
    ]
    TAKEAWAY = ["Exactly two divisors", "2, 3, 5, 7, 11...", "Composites = products", "Sieve removes multiples"]

    def content(self):
        grid = VGroup()
        cells = {}
        nums = list(range(2, 32))
        cols = 6
        for i, n in enumerate(nums):
            r, c = divmod(i, cols)
            sq = Square(side_length=0.8, color=GREY_D, fill_opacity=0.15, stroke_width=2)
            sq.move_to([c * 0.9, -r * 0.9, 0])
            txt = Text(str(n), font_size=22, color=WHITE).move_to(sq.get_center())
            cell = VGroup(sq, txt)
            cells[n] = cell
            grid.add(cell)

        self.fit_main(grid, max_w=6.6, max_h=4.8)
        grid.move_to([-2.6, MAIN_CENTER, 0])

        self.beat(1, anims=[FadeIn(grid, lag_ratio=0.03)])
        self.beat(2)
        prime_anims = [cells[n][0].animate.set_fill(GREEN, opacity=0.55) for n in nums if is_prime(n)]
        self.beat(3, anims=prime_anims)
        plabel = Text("primes", font_size=24, color=GREEN).move_to([3.4, 1.3, 0])
        self.beat(4, anims=[FadeIn(plabel)])
        comp = Text("6 = 2×3\n9 = 3×3", font_size=24, color=ORANGE).move_to([3.4, 0.2, 0])
        self.beat(5, anims=[FadeIn(comp)])
        self.beat(6)
        self.finish(grid, clear=VGroup(plabel, comp))


class GCDScene(NarratedScene):
    TITLE = "The Euclidean Algorithm"
    NARRATION = [
        "The greatest common divisor is the largest number dividing two others.",
        "Let's find the GCD of forty-eight and eighteen.",
        "Divide: forty-eight is two times eighteen, remainder twelve.",
        "Now repeat with eighteen and twelve.",
        "Eighteen is one times twelve, remainder six.",
        "Again with twelve and six: twelve is two times six, remainder zero.",
        "A remainder of zero means we stop.",
        "The last nonzero remainder, six, is the GCD.",
        "GCD divides both numbers.",
        "Replace with remainders.",
        "Stop at remainder 0.",
        "gcd(48, 18) = 6.",
    ]
    TAKEAWAY = ["Largest common divisor", "Use remainders", "Stop at remainder 0", "gcd(48,18) = 6"]

    def content(self):
        title = Text("gcd(48, 18)", font_size=34, color=YELLOW).move_to([0, 2.0, 0])
        s1 = Text("48 = 2 × 18 + 12", font_size=30, color=WHITE).move_to([0, 1.0, 0])
        s2 = Text("18 = 1 × 12 + 6", font_size=30, color=WHITE).move_to([0, 0.2, 0])
        s3 = Text("12 = 2 × 6  + 0", font_size=30, color=WHITE).move_to([0, -0.6, 0])
        ans = Text("gcd = 6", font_size=34, color=GREEN).move_to([0, -1.6, 0])

        self.beat(1)
        self.beat(2, anims=[Write(title)])
        self.beat(3, anims=[FadeIn(s1)])
        self.beat(4, anims=[FadeIn(s2)])
        self.beat(5, anims=[FadeIn(s3)])
        self.beat(6, anims=[s3[-1].animate.set_color(ORANGE), Write(ans)])
        self.finish(VGroup(title, s1, s2, s3), clear=VGroup(ans))


class ModularScene(NarratedScene):
    TITLE = "Modular Arithmetic"
    NARRATION = [
        "Modular arithmetic is the math of wrapping around.",
        "Picture a clock face numbered zero through eleven.",
        "Adding hours moves you around the circle.",
        "Suppose we count fifteen hours forward from zero.",
        "We pass twelve and keep going, landing on three.",
        "So fifteen mod twelve equals three.",
        "We simply keep the remainder after dividing by twelve.",
        "This wraparound powers cryptography and computing.",
        "Arithmetic that wraps around.",
        "Just like a 12-hour clock.",
        "Keep the remainder.",
        "15 mod 12 = 3.",
    ]
    TAKEAWAY = ["Arithmetic that wraps", "Like a 12-hr clock", "Keep the remainder", "15 mod 12 = 3"]

    def content(self):
        clock = Circle(radius=1.8, color=GREY_B, stroke_width=3)
        marks = VGroup()
        for h in range(12):
            ang = np.pi / 2 - h * (2 * np.pi / 12)
            pos = np.array([1.5 * np.cos(ang), 1.5 * np.sin(ang), 0])
            marks.add(Text(str(h), font_size=22, color=WHITE).move_to(pos))
        figure = VGroup(clock, marks)
        self.fit_main(figure, max_w=4.6, max_h=4.6)
        figure.move_to([-3.0, MAIN_CENTER, 0])

        center = clock.get_center()
        ang3 = np.pi / 2 - 3 * (2 * np.pi / 12)
        tip = center + np.array([1.2 * np.cos(ang3), 1.2 * np.sin(ang3), 0])
        hand = Line(center, tip, color=YELLOW, stroke_width=5)
        hl = Dot(tip, radius=0.1, color=YELLOW)

        self.beat(1, anims=[Create(clock), FadeIn(marks)])
        self.beat(2)
        self.beat(3)
        cnt = Text("count 15 hours", font_size=26, color=WHITE).move_to([3.0, 1.4, 0])
        self.beat(4, anims=[FadeIn(cnt)])
        self.beat(5, anims=[Create(hand), FadeIn(hl)])
        eq = Text("15 mod 12 = 3", font_size=32, color=GREEN).move_to([3.0, 0.0, 0])
        self.beat(6, anims=[Write(eq)])
        self.finish(VGroup(figure, hand, hl), clear=VGroup(cnt, eq))


class DivisibilityScene(NarratedScene):
    TITLE = "Divisibility Rules"
    NARRATION = [
        "Divisibility rules let you test factors without long division.",
        "A number is divisible by two if its last digit is even.",
        "It's divisible by three if the sum of its digits is divisible by three.",
        "It's divisible by five if it ends in zero or five.",
        "Take the number three hundred seventy-two.",
        "Its last digit, two, is even, so it's divisible by two.",
        "Its digits sum to twelve, divisible by three, so it passes that test too.",
        "Therefore three seventy-two is divisible by two, three, and six.",
        "÷2: last digit even.",
        "÷3: digit sum ÷ 3.",
        "÷5: ends in 0 or 5.",
        "Fast mental checks.",
    ]
    TAKEAWAY = ["÷2: even last digit", "÷3: digit sum ÷3", "÷5: ends 0 or 5", "Quick mental checks"]

    def content(self):
        r2 = Text("÷2  → last digit even", font_size=28, color=WHITE).move_to([-2.4, 1.8, 0])
        r3 = Text("÷3  → digit sum ÷ 3", font_size=28, color=WHITE).move_to([-2.4, 1.0, 0])
        r5 = Text("÷5  → ends in 0 or 5", font_size=28, color=WHITE).move_to([-2.4, 0.2, 0])
        num = Text("372", font_size=64, color=YELLOW).move_to([3.2, 1.2, 0])
        c2 = Text("2 is even ✓ ÷2", font_size=24, color=GREEN).move_to([3.2, 0.0, 0])
        c3 = Text("3+7+2 = 12 ✓ ÷3", font_size=24, color=GREEN).move_to([3.2, -0.8, 0])
        final = Text("→ divisible by 2, 3, 6", font_size=26, color=ORANGE).move_to([0, -2.0, 0])

        self.beat(1)
        self.beat(2, anims=[FadeIn(r2)])
        self.beat(3, anims=[FadeIn(r3)])
        self.beat(4, anims=[FadeIn(r5)])
        self.beat(5, anims=[Write(num)])
        self.beat(6, anims=[FadeIn(c2), FadeIn(c3)])
        self.finish(VGroup(r2, r3, r5, num, c2, c3), clear=VGroup(final))


class FactorizationScene(NarratedScene):
    TITLE = "Prime Factorization"
    NARRATION = [
        "Every whole number above one breaks into primes in exactly one way.",
        "Let's factor the number sixty.",
        "Sixty splits into two times thirty.",
        "Thirty splits into two times fifteen.",
        "Fifteen splits into three times five, both prime.",
        "Collecting the primes gives two squared times three times five.",
        "No other set of primes can rebuild sixty.",
        "That uniqueness is the fundamental theorem of arithmetic.",
        "Factor down to primes.",
        "Build a factor tree.",
        "60 = 2² × 3 × 5.",
        "The factorization is unique.",
    ]
    TAKEAWAY = ["Unique prime factors", "Build a factor tree", "60 = 2²·3·5", "Primes = atoms"]

    def _node(self, label, x, y, color=WHITE):
        c = Circle(radius=0.36, color=color, fill_opacity=0.15, stroke_width=2).move_to([x, y, 0])
        t = Text(str(label), font_size=24, color=color).move_to([x, y, 0])
        return VGroup(c, t)

    def content(self):
        n60 = self._node(60, 0, 2.0, YELLOW)
        n2a = self._node(2, -1.6, 0.8, GREEN)
        n30 = self._node(30, 0.8, 0.8, WHITE)
        n2b = self._node(2, -0.4, -0.4, GREEN)
        n15 = self._node(15, 1.8, -0.4, WHITE)
        n3 = self._node(3, 0.8, -1.6, GREEN)
        n5 = self._node(5, 2.6, -1.6, GREEN)

        def link(a, b):
            return Line(a.get_center(), b.get_center(), color=GREY_B, stroke_width=2)

        figure = VGroup(n60, n2a, n30, n2b, n15, n3, n5)
        self.fit_main(figure, max_w=6.0, max_h=4.8)
        figure.move_to([-2.4, MAIN_CENTER, 0])

        self.beat(1, anims=[FadeIn(n60)])
        self.beat(2)
        self.beat(3, anims=[Create(link(n60, n2a)), Create(link(n60, n30)),
                            FadeIn(n2a), FadeIn(n30)])
        self.beat(4, anims=[Create(link(n30, n2b)), Create(link(n30, n15)),
                            FadeIn(n2b), FadeIn(n15)])
        self.beat(5, anims=[Create(link(n15, n3)), Create(link(n15, n5)),
                            FadeIn(n3), FadeIn(n5)])
        res = Text("60 = 2² × 3 × 5", font_size=30, color=ORANGE).move_to([3.4, 0.2, 0])
        self.beat(6, anims=[Write(res)])
        self.finish(figure, clear=VGroup(res))


class FibonacciScene(NarratedScene):
    TITLE = "Fibonacci & the Golden Ratio"
    NARRATION = [
        "The Fibonacci sequence grows from the simplest rule.",
        "Start with one and one.",
        "Each new term is the sum of the two before it.",
        "That gives one, one, two, three, five, eight, thirteen, twenty-one.",
        "Now divide each term by the one before it.",
        "Those ratios bounce, then settle toward one point six one eight.",
        "That special number is phi, the golden ratio.",
        "Its spiral shows up in shells, flowers, and art.",
        "Add the last two terms.",
        "1, 1, 2, 3, 5, 8, 13...",
        "Ratios approach φ ≈ 1.618.",
        "That's the golden ratio.",
    ]
    TAKEAWAY = ["Add the last two", "1,1,2,3,5,8,13...", "Ratios → φ ≈ 1.618", "The golden ratio"]

    def content(self):
        seq = Text("1, 1, 2, 3, 5, 8, 13, 21, ...", font_size=32, color=WHITE).move_to([0, 1.6, 0])
        rule = Text("each = sum of previous two", font_size=24, color=GREY_B).move_to([0, 0.8, 0])
        ratios = Text("2/1=2   3/2=1.5   5/3≈1.67\n8/5=1.6   13/8≈1.625", font_size=26,
                      color=BLUE).move_to([0, -0.3, 0])
        phi = Text("→ φ ≈ 1.618", font_size=36, color=YELLOW).move_to([0, -1.7, 0])

        self.beat(1)
        self.beat(2, anims=[Write(seq[0:4])])
        self.beat(3, anims=[FadeIn(rule)])
        self.beat(4, anims=[Write(seq[4:])])
        self.beat(5, anims=[FadeIn(ratios)])
        self.beat(6, anims=[Write(phi)])
        self.finish(VGroup(seq, rule, ratios), clear=VGroup(phi))
