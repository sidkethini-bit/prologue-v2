from manim import *


class ExpLogReflect217Scene(Scene):
    D = [9.60, 8.98, 8.88, 9.03, 8.50, 9.36, 9.79, 8.52, 8.33, 7.85]

    def construct(self):
        d = self.D
        axes = Axes(
            x_range=[-0.5, 4, 1],
            y_range=[-0.5, 4, 1],
            x_length=5.2,
            y_length=5.0,
            axis_config={"include_tip": True},
        ).shift(DOWN * 0.2)

        title = Text("Exp & log: reflection", font_size=36, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.58).to_edge(UP), Create(axes), run_time=0.65)
        diag = DashedLine(axes.c2p(0, 0), axes.c2p(3.5, 3.5), color=GRAY)
        diag_l = MathTex("y=x", font_size=28, color=GRAY).next_to(axes.c2p(3.2, 3.2), UR, buff=0.08)
        self.play(Create(diag), Write(diag_l), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.65 - 0.65)

        self.play(FadeOut(diag_l), run_time=0.5)
        exp_c = ParametricFunction(
            lambda t: axes.c2p(t, np.exp(0.42 * t)),
            t_range=[-0.15, 1.55],
            color=BLUE,
            stroke_width=3,
        )
        p0 = Dot(axes.c2p(0, 1), color=YELLOW)
        self.play(Create(exp_c), FadeIn(p0), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.65)

        self.play(FadeOut(p0), run_time=0.5)
        log_c = ParametricFunction(
            lambda t: axes.c2p(np.log(max(t, 0.08)) / 0.42, t),
            t_range=[0.2, 3.4],
            color=GREEN,
            stroke_width=3,
        )
        p1 = Dot(axes.c2p(1, 0), color=YELLOW)
        self.play(Create(log_c), FadeIn(p1), run_time=0.65)
        self.wait(d[3] - 0.65 - 0.65)

        self.play(FadeOut(p1), run_time=0.5)
        sw = MathTex(r"(a,b)\leftrightarrow(b,a)", font_size=32).shift(UP * 1.05)
        self.play(Write(sw), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.5)

        self.play(FadeOut(sw), run_time=0.5)
        mir = Text("Reflect across y = x to swap inverse graphs", font_size=26).shift(UP * 1.05)
        self.play(FadeIn(mir), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.5)

        self.play(FadeOut(mir), run_time=0.5)
        dr = Text("Domain ↔ range between the pair", font_size=28).shift(UP * 1.05)
        self.play(Write(dr), run_time=0.65)
        self.wait(d[6] - 0.65 - 0.5)

        self.play(FadeOut(dr), run_time=0.5)
        asym = Text("Horizontal asymptotes swap to vertical ones (and vice versa)", font_size=22).shift(UP * 1.0)
        self.play(FadeIn(asym), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5)

        self.play(FadeOut(asym), run_time=0.5)
        inv = MathTex(r"f(f^{-1}(x))=x", font_size=32).shift(UP * 1.05)
        self.play(Write(inv), run_time=0.65)
        self.wait(d[8] - 0.65 - 0.5)

        self.play(FadeOut(inv), run_time=0.5)
        base = Text("Bases in (0,1) flip growth but keep the mirror symmetry", font_size=24).shift(UP * 1.0)
        self.play(FadeIn(base), run_time=0.65)
        self.wait(d[9] - 0.65 - 0.5)

        self.play(FadeOut(base), FadeOut(exp_c), FadeOut(log_c), FadeOut(diag), FadeOut(axes), FadeOut(title), run_time=0.5)
        self.wait(0.5)
