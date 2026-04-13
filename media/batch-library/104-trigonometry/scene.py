from manim import *


class ObliqueTriangleSolve104Scene(Scene):
    D = [7.20, 7.30, 7.39, 7.35, 7.25, 7.27, 7.23, 7.71, 7.11, 7.01]

    def construct(self):
        d = self.D
        A = np.array([-2.0, -0.9, 0])
        B = np.array([1.8, -0.9, 0])
        C = np.array([0.4, 1.4, 0])
        tri = Polygon(A, B, C, color=WHITE, stroke_width=3)
        la = MathTex("a", font_size=30).next_to(Line(B, C).get_center(), RIGHT, buff=0.12)
        lb = MathTex("b", font_size=30).next_to(Line(A, C).get_center(), LEFT, buff=0.1)
        lc = MathTex("c", font_size=30).next_to(Line(A, B).get_center(), DOWN, buff=0.12)
        ang = Angle(Line(A, B), Line(A, C), radius=0.35, other_angle=False)
        gl = MathTex(r"\gamma", font_size=28).next_to(ang.get_center(), LEFT, buff=0.08)

        step = Text("", font_size=28).to_edge(DOWN)
        t0 = Text("Solving oblique triangles", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.5).to_edge(UP), Create(tri), Write(VGroup(la, lb, lc)), run_time=0.65)
        self.wait(d[1] - 0.5 - 0.65)

        self.play(Create(ang), Write(gl), run_time=0.65)
        s1 = Text("SAS: law of cosines first for the third side", font_size=26).to_edge(DOWN)
        self.play(FadeIn(s1), run_time=0.65)
        self.wait(d[2] - 0.65)

        cosf = MathTex(r"c^2=a^2+b^2-2ab\cos\gamma", font_size=30).next_to(s1, UP, buff=0.2)
        self.play(Write(cosf), run_time=0.65)
        self.wait(d[3] - 0.65)

        self.play(FadeOut(cosf), run_time=0.5)
        s2 = Text("Pair each side with the sine of its opposite angle", font_size=26).move_to(s1)
        self.play(ReplacementTransform(s1, s2), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.65)

        self.play(FadeOut(s2), run_time=0.5)
        s3 = Text("ASA or AAS: third angle, then law of sines for sides", font_size=26).to_edge(DOWN)
        self.play(FadeIn(s3), run_time=0.65)
        sinf = MathTex(r"\frac{a}{\sin A}=\frac{b}{\sin B}=\frac{c}{\sin C}", font_size=28).next_to(s3, UP, buff=0.2)
        self.play(Write(sinf), run_time=0.65)
        self.wait(d[5] - 0.5 - 0.65 * 2)

        self.play(FadeOut(s3, sinf), run_time=0.5)
        s4 = Text("SSS: law of cosines for each angle via inverse cosine", font_size=26).to_edge(DOWN)
        self.play(FadeIn(s4), run_time=0.65)
        self.wait(d[6] - 0.5 - 0.65)

        self.play(Indicate(tri, scale_factor=1.04), run_time=0.65)
        s5 = Text("SSA can be ambiguous — check both possible triangles", font_size=26).to_edge(DOWN)
        self.play(ReplacementTransform(s4, s5), run_time=0.65)
        self.wait(d[7] - 0.65)

        self.play(FadeOut(s5), run_time=0.5)
        s6 = Text("Sketch and triangle inequality sanity-check your branch", font_size=26).to_edge(DOWN)
        self.play(FadeIn(s6), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        fin = Text("Cosine for side lengths, sine laws for angle ratios", font_size=28, color=GREEN).move_to(ORIGIN)
        self.play(
            FadeOut(t0, tri, la, lb, lc, ang, gl, s6),
            FadeIn(fin),
            run_time=0.65,
        )
        self.wait(d[9] - 0.65 - 1.0)
        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
