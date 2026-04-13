from manim import *
import numpy as np


class ContinuityDiscontinuitiesScene(Scene):
    D = [5.43, 6.51, 8.45, 6.27, 7.63, 7.99, 7.15, 8.23, 8.02, 6.72]

    def construct(self):
        d = self.D
        sil = 0.55

        # seg 0
        t0 = Text("Continuity vs discontinuity", font_size=40, color=GOLD).to_edge(UP, buff=0.35)
        s0 = Text("Trace the graph with a moving point", font_size=28, color=WHITE).next_to(t0, DOWN, buff=0.25)
        self.play(Write(t0), run_time=0.9)
        self.play(FadeIn(s0), run_time=0.9)
        self.wait(max(0.05, d[0] - 1.8 - sil))
        self.play(FadeOut(t0), FadeOut(s0), run_time=sil)

        axes = Axes(
            x_range=[0, 5.5, 1],
            y_range=[0, 3.2, 1],
            x_length=6.4,
            y_length=3.0,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.35)
        al = axes.get_axis_labels(x_label="x", y_label="y")

        # smooth segment 0..1.2
        p_smooth = [axes.c2p(x, 0.35 + 0.9 * x) for x in np.linspace(0.15, 1.15, 30)]
        g_smooth = VGroup(*[Line(p_smooth[i], p_smooth[i + 1], color=BLUE, stroke_width=3) for i in range(len(p_smooth) - 1)])
        # removable: left to (1.35, 1.5), hole, right from (1.65, 1.5)
        p_l = [axes.c2p(x, 0.35 + 0.9 * x) for x in np.linspace(1.15, 1.34, 12)]
        g_l = VGroup(*[Line(p_l[i], p_l[i + 1], color=BLUE, stroke_width=3) for i in range(len(p_l) - 1)])
        p_r = [axes.c2p(x, 0.35 + 0.9 * x) for x in np.linspace(1.66, 2.0, 14)]
        g_r = VGroup(*[Line(p_r[i], p_r[i + 1], color=BLUE, stroke_width=3) for i in range(len(p_r) - 1)])
        hole_c = axes.c2p(1.5, 0.35 + 0.9 * 1.5)
        hole_ring = Circle(radius=0.07, color=YELLOW, stroke_width=2).move_to(hole_c)
        hole_ring.set_fill(BLACK, opacity=1)
        wrong_dot = Dot(axes.c2p(1.5, 2.35), color=RED, radius=0.08)
        # jump at x = 2.35
        jx = 2.35
        g_jl = Line(axes.c2p(2.0, 2.05), axes.c2p(jx - 0.02, 2.05), color=BLUE, stroke_width=3)
        g_jr = Line(axes.c2p(jx + 0.02, 1.15), axes.c2p(2.75, 1.15), color=BLUE, stroke_width=3)
        jump_vert = DashedLine(axes.c2p(jx, 1.15), axes.c2p(jx, 2.05), color=ORANGE, stroke_width=2)
        # asymptote x = 3.35
        xa = 3.35
        asym = DashedLine(axes.c2p(xa, 0.15), axes.c2p(xa, 2.95), color=RED, stroke_width=2)
        xs_l = np.linspace(2.85, 3.32, 25)
        branch_l = VGroup(
            *[
                Line(axes.c2p(xs_l[i], 0.4 + 0.35 / (xa - xs_l[i])), axes.c2p(xs_l[i + 1], 0.4 + 0.35 / (xa - xs_l[i + 1])), color=PURPLE, stroke_width=3)
                for i in range(len(xs_l) - 1)
            ]
        )
        xs_r = np.linspace(3.38, 4.85, 35)
        branch_r = VGroup(
            *[
                Line(axes.c2p(xs_r[i], 0.4 + 0.35 / (xs_r[i] - xa)), axes.c2p(xs_r[i + 1], 0.4 + 0.35 / (xs_r[i + 1] - xa)), color=PURPLE, stroke_width=3)
                for i in range(len(xs_r) - 1)
            ]
        )

        mover = Dot(axes.c2p(0.2, 0.35 + 0.9 * 0.2), color=GREEN, radius=0.1)

        # seg 1
        cap1 = Text("Smooth piece: point rides the graph", font_size=26, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Create(axes), Write(al), run_time=1.0)
        self.play(Create(g_smooth), FadeIn(mover), Write(cap1), run_time=1.0)
        self.play(mover.animate.move_to(axes.c2p(1.0, 0.35 + 0.9)), run_time=1.2)
        self.wait(max(0.05, d[1] - 3.2 - sil))
        self.play(FadeOut(cap1), run_time=sil)

        # seg 2 removable
        cap2 = Text("Removable: open circle, limits agree", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.3)
        self.play(Create(g_l), Create(g_r), Create(hole_ring), Write(cap2), run_time=1.2)
        self.play(mover.animate.move_to(axes.c2p(1.2, 0.35 + 0.9 * 1.2)), run_time=0.8)
        self.play(FadeIn(wrong_dot), run_time=0.6)
        self.wait(max(0.05, d[2] - 2.6 - sil))
        self.play(FadeOut(cap2), run_time=sil)

        # seg 3 fill hole idea
        cap3 = Text("Redefine the point to plug the hole", font_size=26, color=GREEN).to_edge(DOWN, buff=0.3)
        self.play(Write(cap3), run_time=1.0)
        self.play(Indicate(wrong_dot, scale_factor=1.2), run_time=0.8)
        self.wait(max(0.05, d[3] - 1.8 - sil))
        self.play(FadeOut(cap3), run_time=sil)

        # seg 4 jump
        cap4 = Text("Jump: different left and right heights", font_size=26, color=ORANGE).to_edge(DOWN, buff=0.3)
        self.play(FadeOut(wrong_dot), run_time=0.5)
        self.play(Create(g_jl), Create(g_jr), Create(jump_vert), Write(cap4), run_time=1.2)
        self.play(mover.animate.move_to(axes.c2p(2.2, 2.05)), run_time=0.7)
        self.play(mover.animate.move_to(axes.c2p(2.5, 1.15)), run_time=0.7)
        self.wait(max(0.05, d[4] - 3.1 - sil))
        self.play(FadeOut(cap4), run_time=sil)

        # seg 5 asymptote
        cap5 = Text("Infinite: graph shoots off near asymptote", font_size=24, color=RED).to_edge(DOWN, buff=0.3)
        self.play(Create(asym), Create(branch_l), Create(branch_r), Write(cap5), run_time=1.4)
        self.wait(max(0.05, d[5] - 1.4 - sil))
        self.play(FadeOut(cap5), run_time=sil)

        # seg 6 unbounded
        cap6 = Text("Cannot stay continuous through a blow-up", font_size=26, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(cap6), run_time=1.0)
        self.play(mover.animate.move_to(axes.c2p(3.0, 1.55)), run_time=0.8)
        self.wait(max(0.05, d[6] - 1.8 - sil))
        self.play(FadeOut(cap6), run_time=sil)

        # seg 7 summary labels
        cap7 = Text("Removable • Jump • Infinite", font_size=32, color=GOLD).to_edge(DOWN, buff=0.3)
        self.play(Write(cap7), run_time=1.1)
        self.wait(max(0.05, d[7] - 1.1 - sil))
        self.play(FadeOut(cap7), run_time=sil)

        # seg 8 limits
        cap8 = Text("Continuity: limit exists and matches value", font_size=26, color=TEAL).to_edge(DOWN, buff=0.3)
        self.play(Write(cap8), run_time=1.1)
        self.wait(max(0.05, d[8] - 1.1 - sil))
        self.play(FadeOut(cap8), run_time=sil)

        # seg 9 outro
        fin = Text("Match the story to the picture you see", font_size=30, color=GOLD).move_to(UP * 2.35)
        self.play(Write(fin), run_time=1.0)
        self.wait(max(0.05, d[9] - 1.0 - 1.0 - 0.5))
        self.play(
            FadeOut(fin),
            FadeOut(axes),
            FadeOut(al),
            FadeOut(g_smooth),
            FadeOut(g_l),
            FadeOut(g_r),
            FadeOut(hole_ring),
            FadeOut(g_jl),
            FadeOut(g_jr),
            FadeOut(jump_vert),
            FadeOut(asym),
            FadeOut(branch_l),
            FadeOut(branch_r),
            FadeOut(mover),
            run_time=1.0,
        )
        self.wait(0.5)
