from manim import *


class TrigTriangleRatiosScene(Scene):
    D = [6.46, 8.57, 6.48, 7.78, 6.75, 6.41, 6.91, 7.08, 6.41, 8.26]

    def construct(self):
        d = self.D

        title = Text("SOH–CAH–TOA", font_size=44, color=BLUE)
        sub = Text("Sine and cosine from any right triangle", font_size=28).next_to(title, DOWN, buff=0.25)
        self.play(Write(title), run_time=0.95)
        self.play(FadeIn(sub), run_time=0.65)
        self.wait(d[0] - 0.95 - 0.65)

        self.play(FadeOut(sub), run_time=0.5)
        A = np.array([-2.0, -0.35, 0])
        C = A + np.array([1.8, 0.0, 0])
        B = C + np.array([0.0, 1.2, 0])
        tri1 = Polygon(A, C, B, color=YELLOW, stroke_width=4, fill_opacity=0)
        dot_a = Dot(A, color=WHITE, radius=0.06)
        hyp_ln = Line(A, B, color=WHITE)
        theta_arc = Arc(radius=0.35, start_angle=0, angle=np.arctan2(1.2, 1.8), arc_center=A, color=GREEN)
        opp_lbl = Text("opposite", font_size=26, color=ORANGE).next_to(Line(C, B), LEFT, buff=0.15)
        adj_lbl = Text("adjacent", font_size=28, color=TEAL).next_to(Line(A, C), DOWN, buff=0.18)
        self.play(Create(tri1), FadeIn(dot_a), run_time=0.85)
        self.play(Create(theta_arc), FadeIn(opp_lbl), FadeIn(adj_lbl), run_time=0.85)
        self.wait(d[1] - 0.85 - 0.85)

        hyp_brace = Line(A, B)
        hyp_txt = Text("hypotenuse", font_size=28, color=PURPLE_B).next_to(hyp_brace, UP, buff=0.35)
        self.play(FadeIn(hyp_txt), Indicate(hyp_ln, scale_factor=1.08), run_time=0.75)
        self.wait(d[2] - 0.75)

        soh = MathTex(r"\sin(\theta)=\frac{\mathrm{opp}}{\mathrm{hyp}}", font_size=34)
        soh.to_edge(DOWN, buff=0.35)
        box_s = SurroundingRectangle(soh, color=ORANGE, buff=0.12)
        self.play(Write(soh), Create(box_s), run_time=1.05)
        self.wait(d[3] - 1.05)

        self.play(FadeOut(box_s), run_time=0.5)
        cah = MathTex(r"\cos(\theta)=\frac{\mathrm{adj}}{\mathrm{hyp}}", font_size=34)
        cah.to_edge(DOWN, buff=0.35)
        box_c = SurroundingRectangle(cah, color=TEAL, buff=0.12)
        self.play(ReplacementTransform(soh, cah), Create(box_c), run_time=1.05)
        self.wait(d[4] - 1.05 - 0.5)

        self.play(
            FadeOut(cah),
            FadeOut(box_c),
            FadeOut(hyp_txt),
            FadeOut(title),
            run_time=0.5,
        )
        m_opp = MathTex(r"1.2", font_size=36, color=ORANGE).next_to(Line(C, B), LEFT, buff=0.22)
        m_adj = MathTex(r"1.8", font_size=36, color=TEAL).next_to(Line(A, C), DOWN, buff=0.22)
        m_hyp = MathTex(r"h=\sqrt{1.8^2+1.2^2}", font_size=32, color=PURPLE_B).next_to(hyp_brace, UP, buff=0.28)
        self.play(FadeIn(m_opp), FadeIn(m_adj), FadeIn(m_hyp), run_time=1.0)
        self.wait(d[5] - 1.0 - 0.5)

        A2 = np.array([0.4, -0.35, 0])
        C2 = A2 + np.array([3.6, 0.0, 0])
        B2 = C2 + np.array([0.0, 2.4, 0])
        tri2 = Polygon(A2, C2, B2, color=GOLD, stroke_width=4, fill_opacity=0)
        self.play(
            FadeOut(m_opp),
            FadeOut(m_adj),
            FadeOut(m_hyp),
            FadeOut(opp_lbl),
            FadeOut(adj_lbl),
            FadeOut(theta_arc),
            FadeOut(dot_a),
            FadeOut(hyp_ln),
            ReplacementTransform(tri1, tri2),
            run_time=1.0,
        )
        m_opp2 = MathTex(r"2.4", font_size=36, color=ORANGE).next_to(Line(C2, B2), LEFT, buff=0.2)
        m_adj2 = MathTex(r"3.6", font_size=36, color=TEAL).next_to(Line(A2, C2), DOWN, buff=0.2)
        self.play(FadeIn(m_opp2), FadeIn(m_adj2), run_time=0.75)
        self.wait(d[6] - 1.0 - 0.75)

        r1 = MathTex(r"\frac{1.2}{\sqrt{1.8^2+1.2^2}}", font_size=36, color=ORANGE)
        r2 = MathTex(r"\frac{2.4}{\sqrt{3.6^2+2.4^2}}", font_size=36, color=ORANGE)
        eqsin = MathTex(r"=", font_size=44).scale(0.9)
        row_sin = VGroup(r1, eqsin, r2).arrange(RIGHT, buff=0.25).to_edge(DOWN, buff=0.4)
        self.play(Write(row_sin), run_time=1.0)
        self.wait(d[7] - 1.0)

        self.play(FadeOut(row_sin), run_time=0.5)
        c1 = MathTex(r"\frac{1.8}{\sqrt{1.8^2+1.2^2}}", font_size=34, color=TEAL)
        c2 = MathTex(r"\frac{3.6}{\sqrt{3.6^2+2.4^2}}", font_size=34, color=TEAL)
        eqcos = MathTex(r"=", font_size=44).scale(0.9)
        row_cos = VGroup(c1, eqcos, c2).arrange(RIGHT, buff=0.22).to_edge(DOWN, buff=0.4)
        self.play(Write(row_cos), run_time=1.0)
        self.wait(d[8] - 1.0 - 0.5)

        self.play(FadeOut(row_cos), run_time=0.5)
        fin = Text("Same angles → same ratios (scale does not matter)", font_size=30, color=YELLOW)
        fin.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(fin), Indicate(tri2, scale_factor=1.03), run_time=0.85)
        self.wait(d[9] - 0.85 - 0.5)

        self.play(
            FadeOut(fin),
            FadeOut(tri2),
            FadeOut(m_opp2),
            FadeOut(m_adj2),
            FadeOut(hyp_ln),
            run_time=0.5,
        )
        self.wait(0.5)
