"""Reusable, LaTeX-free visual helpers for narrated scenes."""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN,
    GREY_B,
    LEFT,
    RIGHT,
    UP,
    WHITE,
    Axes,
    Dot,
    Line,
    Rectangle,
    Text,
    VGroup,
)

from base import MAIN_CENTER


def make_axes(x_range, y_range, x_len=6.0, y_len=4.4, x_label="x", y_label="y"):
    """Axes with NO LaTeX (numbers off); returns (axes, label_group)."""
    ax = Axes(
        x_range=x_range,
        y_range=y_range,
        x_length=x_len,
        y_length=y_len,
        axis_config={"include_numbers": False, "include_tip": True,
                     "stroke_width": 2.5, "color": GREY_B},
        tips=True,
    )
    labels = VGroup()
    if x_label:
        labels.add(Text(x_label, font_size=22, color=GREY_B)
                   .next_to(ax.x_axis.get_end(), DOWN, buff=0.18))
    if y_label:
        labels.add(Text(y_label, font_size=22, color=GREY_B)
                   .next_to(ax.y_axis.get_end(), LEFT, buff=0.18))
    return ax, labels


def tick(ax, x, y, label, font_size=20, color=WHITE, direction=DOWN, buff=0.12):
    """A small Text tick label placed at data-point (x, y)."""
    return Text(str(label), font_size=font_size, color=color).next_to(
        ax.c2p(x, y), direction, buff=buff)


def step_list(lines, font_size=28, color=WHITE, buff=0.32, align=LEFT):
    """A vertical list of Text rows (e.g. equation-transformation steps)."""
    g = VGroup(*[Text(s, font_size=font_size, color=color) for s in lines])
    g.arrange(DOWN, buff=buff, aligned_edge=align)
    return g


def bars(values, labels=None, width=0.7, gap=0.45, unit=0.4, color=WHITE,
         label_fs=20, value_fs=20, show_values=True):
    """A simple bar chart as a VGroup, baseline at y=0, growing upward.

    Returns a VGroup; ``bar_group.bars`` is the list of Rectangle bars.
    """
    group = VGroup()
    bar_objs = []
    x = 0.0
    for i, v in enumerate(values):
        h = max(0.04, v * unit)
        r = Rectangle(width=width, height=h, color=color,
                      fill_opacity=0.75, stroke_width=2)
        r.move_to([x, h / 2, 0])
        bar_objs.append(r)
        group.add(r)
        if show_values:
            group.add(Text(str(v), font_size=value_fs, color=WHITE)
                      .next_to(r, UP, buff=0.1))
        if labels and i < len(labels):
            group.add(Text(str(labels[i]), font_size=label_fs, color=GREY_B)
                      .next_to(r, DOWN, buff=0.12))
        x += width + gap
    group.bars = bar_objs
    group.move_to([0, MAIN_CENTER, 0])
    return group


def number_line(x_min, x_max, length=10.0, step=1, label_step=1,
                color=GREY_B, font_size=20):
    """A horizontal number line with Text tick labels (no LaTeX)."""
    nl = Line([-length / 2, 0, 0], [length / 2, 0, 0], color=color, stroke_width=2.5)
    n = x_max - x_min
    ticks = VGroup()
    for k in range(0, n + 1, step):
        val = x_min + k
        xpos = -length / 2 + (k / n) * length
        t = Line([xpos, -0.12, 0], [xpos, 0.12, 0], color=color, stroke_width=2)
        ticks.add(t)
        if (val - x_min) % label_step == 0:
            ticks.add(Text(str(val), font_size=font_size, color=WHITE)
                      .move_to([xpos, -0.4, 0]))
    grp = VGroup(nl, ticks)

    def to_x(val):
        return -length / 2 + ((val - x_min) / n) * length

    grp.to_x = to_x
    grp.line = nl
    return grp
