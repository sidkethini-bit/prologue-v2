from manim import *
import numpy as np


class VectorParallelogramScene(Scene):
    D = [6.528, 5.64, 6.624, 6.192, 5.76, 7.68, 7.92, 6.096]

    def construct(self):
        d = self.D
        sil = 0.55
        O = ORIGIN + DOWN * 0.35 + LEFT * 0.2

        def arr(start, end, color, label_tex, buff_dir=UP):
            v = Arrow(
                start, end, buff=0, color=color, stroke_width=5,
                max_tip_length_to_length_ratio=0.18,
            )
            lbl = MathTex(label_tex, font_size=34, color=color).next_to(end, buff_dir, buff=0.22)
            return VGroup(v, lbl)

        # seg 0
        t0 = Text("Vectors: magnitude and direction", font_size=38, color=GOLD).to_edge(UP, buff=0.35)
        s0 = Text("Forces, displacements, and more", font_size=26, color=WHITE).next_to(t0, DOWN, buff=0.2)
        self.play(Write(t0), FadeIn(s0), run_time=1.6)
        self.wait(max(0.05, d[0] - 1.6))
        self.play(FadeOut(t0), FadeOut(s0), run_time=sil)

        # seg 1 — define u, v from origin
        u_end = O + RIGHT * 2.2 + UP * 0.9
        v_end = O + RIGHT * 1.0 + UP * 2.0
        u_grp = arr(O, u_end, BLUE, r"\vec{u}", UP)
        v_grp = arr(O, v_end, GREEN, r"\vec{v}", LEFT)
        cap = Text("Place tail of one at head of the other", font_size=24, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Create(u_grp[0]), Write(u_grp[1]), run_time=1.2)
        self.play(Create(v_grp[0]), Write(v_grp[1]), run_time=1.2)
        self.play(Write(cap), run_time=1.0)
        self.wait(max(0.05, d[1] - 3.4))
        self.play(FadeOut(cap), run_time=sil)

        # seg 2 — triangle rule: copy v at tip of u
        u_arrow = u_grp[0]
        v_arrow = v_grp[0]
        u_tip = u_arrow.get_end()
        v_copy = Arrow(
            u_tip, u_tip + (v_end - O), buff=0, color=GREEN, stroke_width=5,
            max_tip_length_to_length_ratio=0.18,
        )
        sum_end = u_tip + (v_end - O)
        cap2 = Text("Triangle rule: sum from start to final tip", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.35)
        self.play(Write(cap2), GrowArrow(v_copy), run_time=1.3)
        sum_arrow = Arrow(O, sum_end, buff=0, color=YELLOW, stroke_width=5, max_tip_length_to_length_ratio=0.18)
        sum_lbl = MathTex(r"\vec{u}+\vec{v}", font_size=34, color=YELLOW).next_to(sum_end, UR, buff=0.15)
        self.play(GrowArrow(sum_arrow), Write(sum_lbl), run_time=1.2)
        self.wait(max(0.05, d[2] - 2.5))
        self.play(FadeOut(cap2), run_time=sil)

        # seg 3 — parallelogram setup
        cap3 = Text("Parallelogram rule: both from one origin", font_size=24, color=WHITE).to_edge(DOWN, buff=0.35)
        w_copy = Arrow(v_end, v_end + (u_end - O), buff=0, color=BLUE, stroke_width=4, max_tip_length_to_length_ratio=0.16)
        self.play(Write(cap3), GrowArrow(w_copy), run_time=1.4)
        self.wait(max(0.05, d[3] - 1.4))
        self.play(FadeOut(cap3), run_time=sil)

        # seg 4 — diagonal is sum
        cap4 = Text("Diagonal from origin is the same sum", font_size=26, color=GREEN).to_edge(DOWN, buff=0.35)
        self.play(Write(cap4), run_time=1.0)
        self.wait(max(0.05, d[4] - 1.0))
        self.play(FadeOut(cap4), run_time=sil)

        # seg 5 — linear combination text
        cap5 = Text("Linear combination: c₁u + c₂v with scalars", font_size=24, color=GOLD).to_edge(DOWN, buff=0.35)
        form = MathTex(r"c_1\vec{u} + c_2\vec{v}", font_size=40, color=GOLD).move_to(UP * 2.6)
        self.play(Write(cap5), Write(form), run_time=1.8)
        self.wait(max(0.05, d[5] - 1.8))
        self.play(FadeOut(cap5), run_time=sil)

        # seg 6 — scaled example
        cap6 = Text("Scale, flip, then add—span fills the plane", font_size=24, color=WHITE).to_edge(DOWN, buff=0.35)
        self.play(Write(cap6), run_time=1.2)
        u2 = Arrow(O, O + 1.3 * (u_end - O), buff=0, color=BLUE, stroke_width=4, max_tip_length_to_length_ratio=0.18)
        self.play(ReplacementTransform(u_arrow, u2), run_time=1.0)
        u_arrow = u2
        self.wait(max(0.05, d[6] - 2.2))
        self.play(FadeOut(cap6), FadeOut(form), run_time=sil)

        # seg 7
        fin = Text("Addition and combinations are core to linear algebra", font_size=24, color=GOLD, line_spacing=1.05)
        fin.to_edge(UP, buff=0.45)
        self.play(Write(fin), run_time=1.4)
        self.wait(max(0.05, d[7] - 1.4))
        self.play(
            FadeOut(fin), FadeOut(u_grp[1]), FadeOut(v_grp[1]), FadeOut(sum_lbl),
            FadeOut(u_arrow), FadeOut(v_arrow), FadeOut(v_copy), FadeOut(w_copy), FadeOut(sum_arrow),
            run_time=0.75,
        )
