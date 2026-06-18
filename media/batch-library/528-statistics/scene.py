"""Statistics & probability scenes."""

from __future__ import annotations

import numpy as np
from manim import (
    BLUE,
    DOWN,
    GREEN,
    GREY_B,
    LEFT,
    ORANGE,
    RIGHT,
    UP,
    WHITE,
    YELLOW,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    Line,
    Text,
    VGroup,
    Write,
)

from base import MAIN_CENTER, NarratedScene
from helpers import bars, make_axes


class CenterScene(NarratedScene):
    TITLE = "Mean, Median & Mode"
    NARRATION = [
        "Three numbers describe the center of a data set.",
        "Take the values two, three, three, seven, and ten.",
        "The mean adds them all and divides by how many there are.",
        "That's twenty-five divided by five, which equals five.",
        "The median is the middle value once they're sorted: three.",
        "The mode is the value that appears most often, also three.",
        "Each captures the center in its own way.",
        "Pick the one that best fits your data.",
        "Mean = the average.",
        "Median = the middle value.",
        "Mode = the most frequent.",
        "They can all differ.",
    ]
    TAKEAWAY = ["Mean = average", "Median = middle", "Mode = most frequent", "They can differ"]

    def content(self):
        chart = bars([2, 3, 3, 7, 10], labels=[2, 3, 3, 7, 10], unit=0.32, color=BLUE)
        self.fit_main(chart, max_w=6.2, max_h=4.6)
        chart.move_to([-3.0, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(chart)])
        mean = Text("mean = 25 / 5 = 5", font_size=28, color=YELLOW).move_to([3.2, 1.6, 0])
        self.beat(2, anims=[FadeIn(mean)])
        self.beat(3, anims=[mean.animate.set_color(GREEN)])
        med = Text("median = 3 (middle)", font_size=28, color=WHITE).move_to([3.2, 0.6, 0])
        self.beat(4, anims=[FadeIn(med)])
        mode = Text("mode = 3 (most often)", font_size=28, color=WHITE).move_to([3.2, -0.4, 0])
        self.beat(5, anims=[FadeIn(mode)])
        self.beat(6)
        self.finish(chart, clear=VGroup(mean, med, mode))


class StdDevScene(NarratedScene):
    TITLE = "Standard Deviation"
    NARRATION = [
        "Two data sets can share a mean yet look completely different.",
        "Here is set A: all its points hug the center tightly.",
        "Here is set B: same mean, but the points are spread far apart.",
        "Standard deviation measures that spread numerically.",
        "It is the typical distance of a point from the mean.",
        "A small standard deviation means tightly clustered data.",
        "A large one means the data is widely scattered.",
        "Formally, it is the square root of the variance.",
        "It measures spread, not center.",
        "Same mean can differ in SD.",
        "Small SD = clustered.",
        "SD = √variance.",
    ]
    TAKEAWAY = ["Measures spread", "Same mean ≠ same SD", "Small SD = clustered", "SD = √variance"]

    def _row(self, xs, y, color):
        line = Line([-3, y, 0], [3, y, 0], color=GREY_B, stroke_width=2)
        center = Dot([0, y, 0], radius=0.06, color=YELLOW)
        dots = VGroup(*[Dot([x, y, 0], radius=0.08, color=color) for x in xs])
        return VGroup(line, center, dots)

    def content(self):
        a = self._row([-0.6, -0.3, 0, 0.3, 0.6], 1.0, BLUE)
        alab = Text("Set A — small SD", font_size=22, color=BLUE).next_to(a, UP, buff=0.15)
        b = self._row([-2.4, -1.2, 0, 1.2, 2.4], -1.0, ORANGE)
        blab = Text("Set B — large SD", font_size=22, color=ORANGE).next_to(b, DOWN, buff=0.15)
        figure = VGroup(a, alab, b, blab)
        self.fit_main(figure, max_w=6.6, max_h=4.4)
        figure.move_to([-2.6, MAIN_CENTER, 0])

        self.beat(1)
        self.beat(2, anims=[Create(a[0]), FadeIn(a[1]), FadeIn(a[2]), FadeIn(alab)])
        self.beat(3, anims=[Create(b[0]), FadeIn(b[1]), FadeIn(b[2]), FadeIn(blab)])
        d = Text("SD = typical\ndistance from mean", font_size=24, color=YELLOW).move_to([3.4, 1.0, 0])
        self.beat(4, anims=[FadeIn(d)])
        self.beat(5)
        v = Text("SD = √variance", font_size=26, color=GREEN).move_to([3.4, -0.8, 0])
        self.beat(6, anims=[Write(v)])
        self.finish(figure, clear=VGroup(d, v))


class NormalScene(NarratedScene):
    TITLE = "The Normal Distribution"
    NARRATION = [
        "The normal distribution is the famous bell curve.",
        "Here is its smooth, symmetric, bell-shaped graph.",
        "It peaks right at the mean and tapers off on both sides.",
        "About sixty-eight percent of all data lies within one standard deviation.",
        "About ninety-five percent lies within two standard deviations.",
        "This is called the sixty-eight, ninety-five, ninety-nine-point-seven rule.",
        "Heights, test scores, and errors all follow this shape.",
        "It is the backbone of statistics.",
        "Bell-shaped and symmetric.",
        "Peak sits at the mean.",
        "68% within one σ.",
        "95% within two σ.",
    ]
    TAKEAWAY = ["Symmetric bell curve", "Peak at the mean", "68% within 1σ", "95% within 2σ"]

    def content(self):
        ax, labels = make_axes([-4, 4, 1], [0, 0.5, 0.25], x_len=7.0, y_len=3.4,
                               x_label="", y_label="")
        gauss = lambda x: np.exp(-x**2 / 2) / np.sqrt(2 * np.pi)
        curve = ax.plot(gauss, x_range=[-3.6, 3.6], color=BLUE)
        one = ax.get_area(curve, x_range=[-1, 1], color=GREEN, opacity=0.5)
        two = ax.get_area(curve, x_range=[-2, 2], color=ORANGE, opacity=0.2)
        mean_line = DashedLine(ax.c2p(0, 0), ax.c2p(0, 0.42), color=YELLOW, stroke_width=2)

        figure = VGroup(ax, labels, curve)
        self.fit_main(figure, max_w=8.0, max_h=4.0)
        figure.move_to([0, MAIN_CENTER - 0.2, 0])

        self.beat(1, anims=[Create(ax)])
        self.beat(2, anims=[Create(curve)])
        self.beat(3, anims=[Create(mean_line)])
        l1 = Text("68%", font_size=24, color=GREEN).move_to(ax.c2p(0, 0.18))
        self.beat(4, anims=[FadeIn(one), FadeIn(l1)])
        l2 = Text("95%", font_size=22, color=ORANGE).move_to(ax.c2p(1.5, 0.05))
        self.beat(5, anims=[FadeIn(two), FadeIn(l2)])
        self.beat(6)
        self.finish(VGroup(figure, mean_line, one, two, l1, l2), clear=VGroup())


class ProbabilityScene(NarratedScene):
    TITLE = "Probability Basics"
    NARRATION = [
        "Probability measures how likely something is, on a scale from zero to one.",
        "A fair coin has two equally likely outcomes.",
        "So the probability of heads is one out of two, a half.",
        "A die has six faces, so rolling a four has probability one in six.",
        "In general, probability is favorable outcomes over total outcomes.",
        "Rolling an even number gives three of six, which simplifies to a half.",
        "Zero means impossible; one means absolutely certain.",
        "Everything else lives in between.",
        "P = favorable / total.",
        "Always between 0 and 1.",
        "Coin ½, die face ⅙.",
        "0 = never, 1 = always.",
    ]
    TAKEAWAY = ["P = favorable/total", "Between 0 and 1", "Coin ½, die ⅙", "0=never, 1=always"]

    def content(self):
        scale = Line([-3, 0, 0], [3, 0, 0], color=GREY_B, stroke_width=3)
        t0 = Text("0", font_size=22, color=WHITE).next_to(scale.get_left(), DOWN, buff=0.15)
        t1 = Text("1", font_size=22, color=WHITE).next_to(scale.get_right(), DOWN, buff=0.15)
        imp = Text("impossible", font_size=18, color=GREY_B).next_to(t0, DOWN, buff=0.1)
        cer = Text("certain", font_size=18, color=GREY_B).next_to(t1, DOWN, buff=0.1)
        half = Dot([0, 0, 0], radius=0.09, color=YELLOW)
        halflab = Text("½", font_size=22, color=YELLOW).next_to(half, UP, buff=0.12)
        figure = VGroup(scale, t0, t1, imp, cer, half, halflab).move_to([0, -1.4, 0])

        self.beat(1, anims=[Create(scale), FadeIn(VGroup(t0, t1, imp, cer))])
        coin = Text("Coin: P(H) = 1/2", font_size=28, color=BLUE).move_to([-3.0, 1.4, 0])
        self.beat(2, anims=[FadeIn(coin)])
        self.beat(3, anims=[FadeIn(half), FadeIn(halflab)])
        die = Text("Die: P(4) = 1/6", font_size=28, color=ORANGE).move_to([3.0, 1.4, 0])
        self.beat(4, anims=[FadeIn(die)])
        rule = Text("P = favorable / total", font_size=28, color=YELLOW).move_to([0, 0.9, 0])
        self.beat(5, anims=[Write(rule)])
        even = Text("P(even) = 3/6 = 1/2", font_size=24, color=GREEN).move_to([0, 0.1, 0])
        self.beat(6, anims=[FadeIn(even)])
        self.finish(figure, clear=VGroup(coin, die, rule, even))


class BinomialScene(NarratedScene):
    TITLE = "The Binomial Distribution"
    NARRATION = [
        "Flip a fair coin several times and count how many heads you get.",
        "With four flips, the number of heads can be zero, one, two, three, or four.",
        "But those outcomes are not equally likely.",
        "Counting the ways to get each gives one, four, six, four, one.",
        "The middle results happen far more often than the extremes.",
        "Those numbers are exactly a row of Pascal's triangle.",
        "This bell-like pattern of counts is the binomial distribution.",
        "It governs any fixed number of yes-or-no trials.",
        "Counts the number of successes.",
        "Peaks in the middle.",
        "Heights = Pascal's row.",
        "It's the binomial distribution.",
    ]
    TAKEAWAY = ["Counts successes", "Peaks in the middle", "Heights = Pascal's row", "Binomial distribution"]

    def content(self):
        chart = bars([1, 4, 6, 4, 1], labels=[0, 1, 2, 3, 4], unit=0.5, color=BLUE)
        self.fit_main(chart, max_w=6.4, max_h=4.6)
        chart.move_to([-2.8, MAIN_CENTER, 0])

        self.beat(1)
        self.beat(2)
        self.beat(3, anims=[Create(chart)])
        self.beat(4, anims=[chart.bars[2].animate.set_fill(YELLOW, opacity=0.85)])
        pascal = Text("1  4  6  4  1", font_size=30, color=GREEN).move_to([3.2, 0.8, 0])
        self.beat(5, anims=[FadeIn(pascal)])
        lbl = Text("Pascal's triangle row", font_size=22, color=GREY_B).next_to(pascal, DOWN, buff=0.25)
        self.beat(6, anims=[FadeIn(lbl)])
        self.finish(chart, clear=VGroup(pascal, lbl))


class LawLargeNumbersScene(NarratedScene):
    TITLE = "Law of Large Numbers"
    NARRATION = [
        "The law of large numbers explains why averages become predictable.",
        "Flip a coin and track the running fraction of heads.",
        "At the start, that fraction swings around wildly.",
        "But as the flips pile up, the swings shrink.",
        "The proportion settles in toward one half.",
        "That one half is the true probability of heads.",
        "More trials always pull the average closer to the truth.",
        "It's why casinos and insurers rely on volume.",
        "Averages stabilize over time.",
        "They approach the true probability.",
        "More trials, less wobble.",
        "Here it tends to 0.5.",
    ]
    TAKEAWAY = ["Averages stabilize", "Approach true probability", "More trials = stabler", "Here → 0.5"]

    def content(self):
        ax, labels = make_axes([0, 9, 1], [0, 1, 0.5], x_len=6.4, y_len=3.6,
                               x_label="flips", y_label="P(H)")
        wobble = lambda x: 0.5 + 0.42 * np.sin(3.3 * x + 1) / (1 + 1.6 * x)
        curve = ax.plot(wobble, x_range=[0.12, 8.6], color=BLUE)
        target = DashedLine(ax.c2p(0, 0.5), ax.c2p(9, 0.5), color=YELLOW, stroke_width=2)
        tlab = Text("0.5", font_size=20, color=YELLOW).next_to(ax.c2p(9, 0.5), RIGHT, buff=0.05)

        figure = VGroup(ax, labels, curve, target, tlab)
        self.fit_main(figure, max_w=7.4, max_h=4.4)
        figure.move_to([-1.4, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels)])
        self.beat(2)
        self.beat(3, anims=[Create(curve)])
        self.beat(4, anims=[Create(target), FadeIn(tlab)])
        self.beat(5, anims=[curve.animate.set_stroke(width=5)])
        self.beat(6)
        self.finish(figure, clear=VGroup())


class BestFitScene(NarratedScene):
    TITLE = "Line of Best Fit"
    NARRATION = [
        "When two quantities move together, we summarize them with a line.",
        "Here is a scatter plot of paired measurements.",
        "The dots drift upward from left to right.",
        "We draw the single straight line that fits them best.",
        "It is chosen to make the total distance to the points as small as possible.",
        "Its upward slope signals a positive correlation.",
        "Now we can predict y for a new x by reading off the line.",
        "That is the heart of linear regression.",
        "A line summarizes the trend.",
        "It minimizes total distance.",
        "Upward slope = positive correlation.",
        "Use it to predict y from x.",
    ]
    TAKEAWAY = ["Line summarizes trend", "Minimizes distances", "Upward = positive corr.", "Predicts y from x"]

    def content(self):
        ax, labels = make_axes([0, 8, 1], [0, 8, 1], x_len=5.6, y_len=4.4)
        pts = [(1, 1.4), (1.6, 2.2), (2.3, 2.0), (3, 3.4), (3.6, 3.1),
               (4.3, 4.6), (5, 4.3), (5.7, 5.8), (6.3, 5.5), (7, 6.8)]
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.07, color=BLUE) for x, y in pts])
        line = ax.plot(lambda x: 0.8 * x + 0.7, x_range=[0.5, 7.4], color=YELLOW)

        figure = VGroup(ax, labels, dots, line)
        self.fit_main(figure, max_w=6.4, max_h=5.0)
        figure.move_to([-2.9, MAIN_CENTER, 0])

        self.beat(1, anims=[Create(ax), FadeIn(labels)])
        self.beat(2, anims=[FadeIn(dots, lag_ratio=0.15)])
        self.beat(3)
        self.beat(4, anims=[Create(line)])
        note = Text("minimizes total\ndistance to points", font_size=24, color=GREEN).move_to([3.4, 0.8, 0])
        self.beat(5, anims=[FadeIn(note)])
        corr = Text("positive correlation", font_size=24, color=YELLOW).move_to([3.4, -0.6, 0])
        self.beat(6, anims=[FadeIn(corr)])
        self.finish(figure, clear=VGroup(note, corr))
