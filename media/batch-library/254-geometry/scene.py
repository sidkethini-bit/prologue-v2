from manim import *
import numpy as np


class DilationScene(Scene):
    D = [7.75, 8.32, 5.13, 13.32, 9.36, 6.74, 8.71, 11.92] * 8

    def construct(self):
        d = self.D

        title = Text("Dilation: Scaling from a Center", font_size=34, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        intro = Text("Dilation resizes a figure by a scale factor from a fixed center point.",
                      font_size=24).next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(intro), run_time=0.8)
        self.wait(d[0] - 1.8)

        self.play(FadeOut(intro), run_time=0.3)
        center = ORIGIN + LEFT * 2
        c_dot = Dot(center, color=RED, radius=0.08)
        c_lbl = MathTex("O", font_size=28, color=RED).next_to(c_dot, DL, buff=0.1)
        self.play(FadeIn(c_dot), Write(c_lbl), run_time=0.6)
        self.wait(d[1] - 0.6)

        pts = [np.array([0, 0, 0]), np.array([1.5, 0, 0]), np.array([0.5, 1.2, 0])]
        tri = Polygon(*pts, color=BLUE, fill_opacity=0.2)
        labels = VGroup(
            MathTex("A", font_size=24).next_to(pts[0], DL, buff=0.1),
            MathTex("B", font_size=24).next_to(pts[1], DR, buff=0.1),
            MathTex("C", font_size=24).next_to(pts[2], UP, buff=0.1),
        )
        self.play(Create(tri), Write(labels), run_time=1.0)
        self.wait(d[2] - 1.0)

        k_text = MathTex("k = 2", font_size=32, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(Write(k_text), run_time=0.6)
        big_pts = [center + 2 * (p - center) for p in pts]
        rays = VGroup(*[DashedLine(center, bp + 0.3 * (bp - center) / np.linalg.norm(bp - center),
                                    color=GREY, stroke_width=1.5) for bp in big_pts])
        big_tri = Polygon(*big_pts, color=GREEN, fill_opacity=0.15)
        big_labels = VGroup(
            MathTex("A'", font_size=24, color=GREEN).next_to(big_pts[0], DL, buff=0.1),
            MathTex("B'", font_size=24, color=GREEN).next_to(big_pts[1], DR, buff=0.1),
            MathTex("C'", font_size=24, color=GREEN).next_to(big_pts[2], UP, buff=0.1),
        )
        self.play(Create(rays), run_time=0.8)
        self.play(TransformFromCopy(tri, big_tri), Write(big_labels), run_time=1.2)
        self.wait(d[3] - 2.0)

        self.play(FadeOut(VGroup(big_tri, big_labels, rays, k_text)), run_time=0.5)
        k2_text = MathTex(r"k = \tfrac{1}{2}", font_size=32, color=ORANGE).to_edge(DOWN, buff=0.5)
        small_pts = [center + 0.5 * (p - center) for p in pts]
        small_tri = Polygon(*small_pts, color=ORANGE, fill_opacity=0.15)
        small_labels = VGroup(
            MathTex("A''", font_size=22, color=ORANGE).next_to(small_pts[0], DL, buff=0.08),
            MathTex("B''", font_size=22, color=ORANGE).next_to(small_pts[1], DR, buff=0.08),
            MathTex("C''", font_size=22, color=ORANGE).next_to(small_pts[2], UP, buff=0.08),
        )
        small_rays = VGroup(*[DashedLine(center, sp, color=GREY, stroke_width=1.5) for sp in small_pts])
        self.play(Write(k2_text), Create(small_rays), run_time=0.8)
        self.play(TransformFromCopy(tri, small_tri), Write(small_labels), run_time=1.0)
        self.wait(d[4] - 1.8)

        self.play(FadeOut(VGroup(small_tri, small_labels, small_rays, k2_text)), run_time=0.4)
        formula = MathTex(r"A' = O + k(A - O)", font_size=32).to_edge(DOWN, buff=0.5)
        explain = Text("Each vertex moves k times farther from center O.",
                        font_size=22).next_to(formula, DOWN, buff=0.2)
        self.play(Write(formula), FadeIn(explain), run_time=1.0)
        self.wait(d[5] - 1.0)

        self.play(FadeOut(explain), run_time=0.3)
        example = VGroup(
            MathTex(r"O=(0,0),\; A=(1,0),\; k=2", font_size=28),
            MathTex(r"A' = (0,0) + 2((1,0)-(0,0)) = (2,0)", font_size=28),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.4)
        self.play(FadeOut(formula), Write(example), run_time=1.0)
        self.wait(d[6] - 1.0)

        self.play(FadeOut(VGroup(tri, labels, c_dot, c_lbl, example, title)), run_time=0.5)
        kt = Text("Key Takeaway", font_size=36, color=GOLD).to_edge(UP)
        body = Text("Dilation scales every point by factor k from a center.\nk > 1 enlarges, 0 < k < 1 shrinks.",
                     font_size=24).next_to(kt, DOWN, buff=0.5)
        self.play(Write(kt), FadeIn(body), run_time=1.2)
        self.wait(d[7] - 1.2)
        self.wait(5)
