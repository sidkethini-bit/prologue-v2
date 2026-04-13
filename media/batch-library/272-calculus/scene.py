from manim import *


class TrigSub272Scene(Scene):
    D = [8.19, 7.99, 7.18, 7.61, 6.58, 6.91, 6.72, 7.06, 5.69, 7.08]

    def construct(self):
        d = self.D

        title = Text("Trigonometric substitution", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(title.animate.scale(0.78).to_edge(UP), run_time=0.55)
        sub = MathTex(r"x=a\sin\theta", font_size=40, color=YELLOW).shift(UP * 0.95)
        self.play(Write(sub), run_time=0.65)
        self.wait(d[1] - 0.55 - 0.65)

        self.play(FadeOut(sub), run_time=0.5)
        tri = Polygon(
            ORIGIN,
            RIGHT * 2.2,
            RIGHT * 2.2 + UP * 1.5,
            color=WHITE,
            stroke_width=3,
        ).shift(DOWN * 0.35 + LEFT * 0.3)
        hyp = MathTex(r"a", font_size=32).next_to(tri, UP, buff=0.15).shift(RIGHT * 0.4)
        opp = MathTex(r"x", font_size=32).next_to(tri, RIGHT, buff=0.12)
        adj = MathTex(r"\sqrt{a^2-x^2}", font_size=26).next_to(tri, DOWN, buff=0.12).shift(LEFT * 0.2)
        self.play(Create(tri), run_time=0.65)
        self.play(Write(hyp), Write(opp), Write(adj), run_time=0.65)
        self.wait(d[2] - 0.5 - 0.65 - 0.65)

        self.play(FadeOut(adj), run_time=0.5)
        simp = MathTex(r"\sqrt{a^2-x^2}=a\cos\theta", font_size=32).shift(DOWN * 1.55)
        self.play(Write(simp), run_time=0.65)
        self.wait(d[3] - 0.5 - 0.65)

        self.play(FadeOut(simp), run_time=0.5)
        dx = MathTex(r"dx=a\cos\theta\,d\theta", font_size=34).shift(DOWN * 1.55)
        self.play(Write(dx), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.65)

        self.play(FadeOut(dx), run_time=0.5)
        back = Text("Integrate in theta, then read sides from the triangle", font_size=24).shift(UP * 1.05)
        self.play(FadeIn(back), run_time=0.65)
        self.wait(d[5] - 0.5 - 0.65)

        self.play(FadeOut(back), run_time=0.5)
        tanu = MathTex(r"x=a\tan\theta\ \text{for }\sqrt{x^2+a^2}", font_size=28).shift(UP * 0.85)
        self.play(Write(tanu), run_time=0.65)
        self.wait(d[6] - 0.5 - 0.65)

        self.play(FadeOut(tanu), run_time=0.5)
        secu = MathTex(r"x=a\sec\theta\ \text{for }\sqrt{x^2-a^2}", font_size=28).shift(UP * 0.85)
        self.play(Write(secu), run_time=0.65)
        self.wait(d[7] - 0.5 - 0.65)

        self.play(FadeOut(secu), run_time=0.5)
        geom = Text("Triangles track signs and quadrants while you manipulate symbols", font_size=22).shift(UP * 1.0)
        self.play(FadeIn(geom), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(geom), run_time=0.5)
        fin = Text("Substitution links radicals to geometry you can draw", font_size=28).shift(UP * 1.0)
        self.play(Write(fin), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(FadeOut(fin), FadeOut(hyp), FadeOut(opp), FadeOut(tri), FadeOut(title), run_time=0.65)
        self.wait(0.5)
