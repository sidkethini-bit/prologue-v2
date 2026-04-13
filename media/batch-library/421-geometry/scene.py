from manim import *
import numpy as np


class PrismPyramidVolumeScene(Scene):
    D = [8.83, 9.69, 5.61, 7.82, 8.88, 8.42, 10.41, 9.98] * 8

    def construct(self):
        d = self.D

        title = Text("Volume: Prisms & Pyramids", font_size=34, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        intro = Text("Two solids, same base and height, very different volumes.",
                      font_size=24).next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(intro), run_time=0.8)
        self.wait(d[0] - 1.8)

        self.play(FadeOut(intro), run_time=0.4)
        w, ht = 1.1, 1.2
        skew = np.array([0.5, 0.3, 0])
        base = [np.array([-w, -ht, 0]), np.array([w, -ht, 0]),
                np.array([w, ht, 0]), np.array([-w, ht, 0])]
        back = [b + skew for b in base]
        front_face = Polygon(*base, color=BLUE_C, fill_opacity=0.3)
        top_face = Polygon(base[2], base[3], back[3], back[2], color=BLUE_D, fill_opacity=0.4)
        right_face = Polygon(base[1], base[2], back[2], back[1], color=BLUE_B, fill_opacity=0.25)
        depth_edges = VGroup(*[Line(b, bk, color=GREY_B, stroke_width=1.5) for b, bk in zip(base, back)])
        prism = VGroup(front_face, right_face, top_face, depth_edges).shift(LEFT * 0.5)
        b_lbl = MathTex("B", font_size=28, color=BLUE).next_to(prism, DOWN, buff=0.15)
        self.play(FadeIn(prism), Write(b_lbl), run_time=1.0)
        self.wait(d[1] - 1.0)

        f_prism = MathTex(r"V_{\text{prism}} = B \times h", font_size=34).to_edge(DOWN, buff=0.6)
        self.play(Write(f_prism), run_time=1.0)
        self.wait(d[2] - 1.0)

        self.play(FadeOut(VGroup(prism, b_lbl, f_prism)), run_time=0.5)

        apex = np.array([0, 2.0, 0])
        pyr_base = [np.array([-w, -0.8, 0]), np.array([w, -0.8, 0]),
                    np.array([w + 0.5, -0.4, 0]), np.array([-w + 0.5, -0.4, 0])]
        pyr_faces = VGroup(*[Polygon(b1, b2, apex, color=TEAL_C, fill_opacity=0.3)
                             for b1, b2 in zip(pyr_base, pyr_base[1:] + [pyr_base[0]])])
        pyr_bottom = Polygon(*pyr_base, color=TEAL_B, fill_opacity=0.2)
        pyramid = VGroup(pyr_bottom, pyr_faces).shift(LEFT * 0.5)
        self.play(FadeIn(pyramid), run_time=1.0)
        self.wait(d[3] - 1.0)

        f_pyr = MathTex(r"V_{\text{pyramid}} = \tfrac{1}{3} B \times h", font_size=34).to_edge(DOWN, buff=0.6)
        self.play(Write(f_pyr), run_time=1.0)
        self.wait(d[4] - 1.0)

        self.play(FadeOut(VGroup(pyramid, f_pyr)), run_time=0.5)
        bar_w = 5.0
        prism_bar = Rectangle(width=bar_w, height=0.6, color=BLUE_C, fill_opacity=0.4)
        tw = bar_w / 3
        cuts = VGroup(
            Line(prism_bar.get_left() + RIGHT * tw + UP * 0.3,
                 prism_bar.get_left() + RIGHT * tw + DOWN * 0.3, color=WHITE),
            Line(prism_bar.get_left() + RIGHT * 2 * tw + UP * 0.3,
                 prism_bar.get_left() + RIGHT * 2 * tw + DOWN * 0.3, color=WHITE),
        )
        pyr_slab = Rectangle(width=tw - 0.05, height=0.55, color=TEAL_B, fill_opacity=0.7)
        pyr_slab.align_to(prism_bar, LEFT).shift(RIGHT * 0.025)
        thirds = VGroup(*[Text("1/3", font_size=22).move_to(
            prism_bar.get_left() + RIGHT * (tw * (i + 0.5))) for i in range(3)])
        cmp = VGroup(prism_bar, cuts, pyr_slab, thirds)
        cmp_txt = Text("The pyramid fills exactly one-third of the prism.",
                        font_size=24).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(prism_bar), Create(cuts), FadeIn(pyr_slab), Write(thirds), run_time=1.2)
        self.play(FadeIn(cmp_txt), run_time=0.6)
        self.wait(d[5] - 1.8)

        self.play(FadeOut(VGroup(cmp, cmp_txt)), run_time=0.5)
        nums = VGroup(
            MathTex(r"B = 12 \text{ sq units}, \quad h = 5", font_size=32),
            MathTex(r"V_{\text{prism}} = 12 \times 5 = 60", font_size=32),
            MathTex(r"V_{\text{pyramid}} = \tfrac{1}{3}(12)(5) = 20", font_size=32),
        ).arrange(DOWN, buff=0.35).move_to(ORIGIN)
        self.play(LaggedStart(*[Write(m) for m in nums], lag_ratio=0.4), run_time=2.0)
        self.wait(d[6] - 2.0)

        self.play(FadeOut(VGroup(nums, title)), run_time=0.5)
        kt = Text("Key Takeaway", font_size=36, color=GOLD).to_edge(UP)
        body = Text("Prism = B x h.  Pyramid = 1/3 x B x h.",
                     font_size=24).next_to(kt, DOWN, buff=0.5)
        self.play(Write(kt), FadeIn(body), run_time=1.2)
        self.wait(d[7] - 1.2)
        self.wait(5)
