from manim import *


class LawOfCosinesSquares103Scene(Scene):
    D = [6.94, 5.55, 8.07, 10.35, 8.40, 7.95, 7.99, 7.47, 7.85, 6.74]

    def construct(self):
        d = self.D
        A = np.array([-2.2, -1.0, 0])
        B = np.array([2.0, -1.0, 0])
        C = np.array([0.6, 1.5, 0])
        tri = Polygon(A, B, C, color=WHITE, stroke_width=3)
        la = MathTex("a", font_size=32).next_to(Line(B, C).get_center(), RIGHT, buff=0.15)
        lb = MathTex("b", font_size=32).next_to(Line(A, C).get_center(), LEFT, buff=0.15)
        lc = MathTex("c", font_size=32).next_to(Line(A, B).get_center(), DOWN, buff=0.15)

        def square_on(p, q, outward=1.0):
            v = q - p
            n = np.array([-v[1], v[0], 0])
            n = n / np.linalg.norm(n) * 0.9 * outward
            r = p + v
            return Polygon(p, r, r + n, p + n, color=BLUE, stroke_width=2, fill_opacity=0.12)

        sq_c = square_on(A, B, outward=1.0)
        sq_a = square_on(B, C, outward=1.0)
        sq_b = square_on(C, A, outward=-1.0)

        t0 = Text("Law of cosines: Pythagoras plus correction", font_size=32, weight=BOLD).to_edge(UP)
        self.play(Write(t0), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(t0.animate.scale(0.52).to_edge(UP), run_time=0.5)
        self.play(Create(tri), Write(VGroup(la, lb, lc)), run_time=0.65)
        self.wait(d[1] - 0.5 - 0.65)

        self.play(Create(sq_c), Create(sq_a), Create(sq_b), run_time=0.65)
        self.wait(d[2] - 0.65)

        form = MathTex(r"c^2=a^2+b^2-2ab\cos\gamma", font_size=34).to_edge(DOWN)
        self.play(Write(form), run_time=0.65)
        self.wait(d[3] - 0.65)

        right_note = Text("Right angle ⇒ cos γ = 0 ⇒ Pythagoras", font_size=26).next_to(form, UP, buff=0.15)
        self.play(FadeIn(right_note), run_time=0.65)
        self.wait(d[4] - 0.65)

        self.play(FadeOut(right_note), run_time=0.5)
        obt = Text("Obtuse γ: cos γ < 0 lengthens c²", font_size=26).next_to(form, UP, buff=0.15)
        self.play(FadeIn(obt), run_time=0.65)
        self.wait(d[5] - 0.5 - 0.65)

        acu = Text("Acute γ: cos γ > 0 shortens c²", font_size=26).next_to(form, UP, buff=0.15)
        self.play(ReplacementTransform(obt, acu), run_time=0.65)
        self.wait(d[6] - 0.65)

        self.play(Indicate(sq_a, scale_factor=1.05), Indicate(sq_b, scale_factor=1.05), run_time=0.65)
        self.wait(d[7] - 0.65)

        self.play(FadeOut(form), FadeOut(acu), run_time=0.5)
        mid = Text("Squares still mean squared side lengths; cosine couples the oblique angle", font_size=26).to_edge(DOWN)
        self.play(FadeIn(mid), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        fin = Text("Oblique triangles generalize a²+b²=c² with −2ab cos γ", font_size=28, color=GREEN).move_to(ORIGIN + UP * 0.2)
        self.play(
            FadeOut(t0, tri, la, lb, lc, sq_c, sq_a, sq_b, mid),
            FadeIn(fin),
            run_time=0.65,
        )
        self.wait(d[9] - 0.65 - 1.0)
        self.play(FadeOut(fin), run_time=0.5)
        self.wait(0.5)
