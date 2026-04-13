from manim import *
import numpy as np


class Distance3DScene(Scene):
    D = [7.44, 7.39, 9.24, 8.37, 17.83, 14.23, 10.46, 9.04] * 8

    def construct(self):
        d = self.D

        title = Text("3D Distance Formula", font_size=36, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        intro = Text("Extending the 2D distance formula into three dimensions.",
                      font_size=24).next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(intro), run_time=0.8)
        self.wait(d[0] - 1.8)

        self.play(FadeOut(intro), run_time=0.3)
        f2d = MathTex(r"d_{2D} = \sqrt{(\Delta x)^2 + (\Delta y)^2}", font_size=34).move_to(UP * 0.5)
        self.play(Write(f2d), run_time=1.0)
        self.wait(d[1] - 1.0)

        ex2d = MathTex(r"d = \sqrt{3^2 + 4^2} = 5", font_size=30).to_edge(DOWN, buff=0.5)
        self.play(Write(ex2d), run_time=0.8)
        self.wait(d[2] - 0.8)

        self.play(FadeOut(VGroup(f2d, ex2d)), run_time=0.5)
        ext = Text("Add a z-axis — distance becomes a space diagonal.",
                     font_size=24, color=BLUE_B).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(ext), run_time=0.6)
        self.wait(d[3] - 0.6)

        self.play(FadeOut(ext), run_time=0.3)

        def iso(x, y, z):
            return np.array([x * 0.4 + z * 0.22, y * 0.4 + z * 0.15, 0])

        vdx, vdy, vdz = 3.0, 4.0, 4.5
        pts = {}
        for name, (x, y, z) in [("A", (0, 0, 0)), ("B", (vdx, 0, 0)),
                                  ("C", (vdx, vdy, 0)), ("D", (0, vdy, 0)),
                                  ("E", (0, 0, vdz)), ("F", (vdx, 0, vdz)),
                                  ("G", (vdx, vdy, vdz)), ("H", (0, vdy, vdz))]:
            pts[name] = iso(x, y, z)

        edge_pairs = [("A","B"),("B","C"),("C","D"),("D","A"),
                      ("E","F"),("F","G"),("G","H"),("H","E"),
                      ("A","E"),("B","F"),("C","G"),("D","H")]
        wireframe = VGroup(*[Line(pts[a], pts[b], color=BLUE_D, stroke_width=1.5)
                             for a, b in edge_pairs])
        center = sum(pts.values()) / len(pts)
        shift = -center + LEFT * 1.5 + DOWN * 0.2
        wireframe.shift(shift)

        a_p, b_p, c_p, g_p = pts["A"]+shift, pts["B"]+shift, pts["C"]+shift, pts["G"]+shift
        e_p = pts["E"]+shift

        a_label = MathTex("A", font_size=28, color=WHITE).next_to(a_p, DOWN + LEFT, buff=0.12)
        c_label = MathTex("C", font_size=28, color=WHITE).next_to(c_p, RIGHT, buff=0.12)
        g_label = MathTex("G", font_size=28, color=WHITE).next_to(g_p, UR, buff=0.12)

        dx_lbl = MathTex(r"\Delta x = 3", font_size=34, color=RED)
        dx_lbl.next_to(Line(a_p, b_p).get_center(), DOWN, buff=0.3)
        dy_lbl = MathTex(r"\Delta y = 4", font_size=34, color=GREEN)
        dy_lbl.next_to(Line(b_p, c_p).get_center(), RIGHT, buff=0.3)
        dz_lbl = MathTex(r"\Delta z = 12", font_size=34, color=PURPLE_B)
        dz_lbl.next_to(Line(a_p, e_p).get_center(), LEFT, buff=0.4)

        diag_floor = DashedLine(a_p, c_p, color=ORANGE, stroke_width=2.5)
        diag_space = Line(a_p, g_p, color=YELLOW, stroke_width=3)
        df_lbl = MathTex("d_f", font_size=30, color=ORANGE)
        df_lbl.next_to(diag_floor.get_center(), DOWN + RIGHT * 0.3, buff=0.15)

        self.play(Create(wireframe), run_time=1.0)
        self.play(Write(a_label), Write(c_label), Write(g_label), run_time=0.4)
        self.play(Write(dx_lbl), Write(dy_lbl), Write(dz_lbl), run_time=0.8)
        self.play(Create(diag_floor), Write(df_lbl), run_time=0.6)
        self.play(Create(diag_space), run_time=0.5)
        self.wait(d[4] - 3.3)

        breakdown = VGroup(
            MathTex(r"d_f = \sqrt{\Delta x^2 + \Delta y^2}", font_size=30),
            MathTex(r"d = \sqrt{d_f^2 + \Delta z^2}", font_size=30),
            MathTex(r"= \sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}", font_size=30, color=YELLOW),
        ).arrange(DOWN, buff=0.25).shift(RIGHT * 2.8)
        self.play(Write(breakdown), run_time=1.2)
        self.wait(d[5] - 1.2)

        nums = VGroup(
            MathTex(r"d_f = \sqrt{9+16} = 5", font_size=30),
            MathTex(r"d = \sqrt{25+144} = \sqrt{169} = 13", font_size=30),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.35)
        self.play(Write(nums), run_time=1.0)
        self.wait(d[6] - 1.0)

        self.play(FadeOut(VGroup(wireframe, a_label, c_label, g_label,
                                  dx_lbl, dy_lbl, dz_lbl,
                                  diag_floor, df_lbl, diag_space,
                                  breakdown, nums, title)), run_time=0.5)
        kt = Text("Key Takeaway", font_size=36, color=GOLD).to_edge(UP)
        body = MathTex(r"d = \sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}", font_size=38)
        body.next_to(kt, DOWN, buff=0.5)
        sub = Text("Add the z-term under the radical — that's it!", font_size=24)
        sub.next_to(body, DOWN, buff=0.3)
        self.play(Write(kt), Write(body), FadeIn(sub), run_time=1.2)
        self.wait(d[7] - 1.2)
        self.wait(5)
