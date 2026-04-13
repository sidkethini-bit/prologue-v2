from manim import *


class GenScene419(Scene):
    def construct(self):
        D = [7.39, 5.37, 8.11, 6.38, 7.44, 9.02, 6.93, 10.77] * 8
        i = 0
        title = Text("Exterior Angles of a Convex Pentagon", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.55
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        R = 1.85
        verts = [R * np.array([np.cos(a), np.sin(a), 0]) for a in np.linspace(PI / 2, PI / 2 + TAU, 6)[:-1]]
        pent = Polygon(*verts, color=BLUE, stroke_width=4)
        labs = VGroup(*[MathTex(f"V{k+1}", font_size=22).next_to(verts[k], verts[k], buff=0.18) for k in range(5)])
        cap = Text("Regular pentagon: five vertices, five sides", font_size=22).to_edge(DOWN, buff=0.32)
        main = VGroup(pent, labs, cap)
        rt = 1.1
        self.play(Create(pent), Write(labs), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        ext_arcs = VGroup()
        ext_labs = VGroup()
        for k in range(5):
            B = verts[k]
            prv, nxt = verts[k - 1], verts[(k + 1) % 5]
            e1, e2 = B - prv, nxt - B
            m = (e1 / np.linalg.norm(e1) + e2 / np.linalg.norm(e2))
            m = m / max(np.linalg.norm(m), 1e-6)
            ext_arcs.add(ArcBetweenPoints(B + 0.22 * e1 / np.linalg.norm(e1), B + 0.22 * e2 / np.linalg.norm(e2), color=YELLOW, stroke_width=3))
            ext_labs.add(MathTex(r"72^\circ", font_size=22, color=YELLOW).next_to(B, m, buff=0.42))
        cap2 = Text("Each exterior turn equals 360°/5 = 72°", font_size=22).to_edge(DOWN, buff=0.3)
        main2 = VGroup(main, ext_arcs, ext_labs, cap2)
        rt = 0.35
        self.play(FadeOut(cap), run_time=rt)
        r0 = rt
        rt = 1.2
        self.play(Create(ext_arcs), Write(ext_labs), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        sumt = MathTex(r"72^\circ\times 5 = 360^\circ", font_size=26).shift(UP * 1.2)
        cap3 = Text("Walking once around rotates your heading a full circle", font_size=22).to_edge(DOWN, buff=0.3)
        main3 = VGroup(pent, labs, ext_arcs, ext_labs, sumt, cap3)
        rt = 0.35
        self.play(FadeOut(cap2), run_time=rt)
        r0 = rt
        rt = 1.0
        self.play(Write(sumt), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        anyp = Text("The same walk-around total works for ANY convex polygon", font_size=22).shift(UP * 0.05)
        main4 = VGroup(pent, labs, ext_arcs, ext_labs, sumt, anyp)
        rt = 0.35
        self.play(FadeOut(cap3), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(anyp), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        reg = Text("For a regular n-gon each exterior is 360°/n; the sum stays 360°", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(anyp), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(reg), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        intnote = Text("Interior + exterior at a vertex lie on a straight walk (supplementary)", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(reg), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(intnote), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, pent, labs, ext_arcs, ext_labs, sumt, intnote)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "Walking the perimeter of a convex polygon rotates your direction by the\nsum of exterior angles—always one full turn: 360° (here 5 × 72°).",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.05
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
