from manim import *


class ExpressionVsEquationScene(Scene):
    D = [5.45, 5.83, 5.6, 5.08, 5.75, 5.0, 4.92, 5.38, 4.92, 5.3]

    def construct(self):
        d = self.D
        title = Text("Expression vs equation", font_size=44, color=BLUE)
        self.play(Write(title), run_time=1.5)
        self.wait(d[0] - 1.5)

        self.play(title.animate.scale(0.55).to_edge(UP), run_time=0.55)
        expr_lbl = Text("Expression", font_size=32, color=YELLOW).shift(LEFT * 3 + UP * 0.3)
        eq_lbl = Text("Equation", font_size=32, color=GREEN).shift(RIGHT * 3 + UP * 0.3)
        self.play(FadeIn(expr_lbl), FadeIn(eq_lbl), run_time=0.65)
        self.wait(d[1] - 0.65 - 0.55)

        self.play(FadeOut(expr_lbl), FadeOut(eq_lbl), run_time=0.3)
        exdef = Text("Combine numbers, variables, operations", font_size=28).move_to(ORIGIN)
        self.play(Write(exdef), run_time=0.85)
        self.wait(d[2] - 0.85 - 0.3)

        self.play(FadeOut(exdef), run_time=0.3)
        sub = MathTex(r"x=4", font_size=48)
        ev = MathTex(r"2x+3 \rightarrow 11", font_size=44)
        ev.next_to(sub, DOWN, buff=0.5)
        grp = VGroup(sub, ev)
        self.play(Write(sub), run_time=0.55)
        self.play(Write(ev), run_time=0.75)
        self.wait(d[3] - 0.55 - 0.75 - 0.3)

        self.play(FadeOut(grp), run_time=0.35)
        eqdef = Text("Two sides equal — often find a variable", font_size=30)
        self.play(Write(eqdef), run_time=0.8)
        self.wait(d[4] - 0.8 - 0.35)

        self.play(FadeOut(eqdef), run_time=0.3)
        eqn = MathTex(r"3x+5=14", font_size=50)
        self.play(Write(eqn), run_time=0.85)
        self.wait(d[5] - 0.85 - 0.3)

        self.play(eqn.animate.shift(UP * 0.6), run_time=0.35)
        sol = MathTex(r"x=3", font_size=44, color=GREEN).next_to(eqn, DOWN, buff=0.45)
        self.play(Write(sol), run_time=0.55)
        self.wait(d[6] - 0.55 - 0.35)

        self.play(FadeOut(sol), FadeOut(eqn), run_time=0.35)
        cmp = VGroup(
            Text("Evaluate → one value", font_size=28, color=YELLOW),
            Text("Solve → unknown value(s)", font_size=28, color=GREEN),
        ).arrange(DOWN, buff=0.45)
        self.play(FadeIn(cmp), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.35)

        self.play(FadeOut(cmp), run_time=0.3)
        tip = Text("Notice which kind you have before you start", font_size=30)
        self.play(Write(tip), run_time=0.75)
        self.wait(d[8] - 0.75 - 0.3)

        self.play(FadeOut(tip), FadeOut(title), run_time=0.35)
        sumry = Text("Expressions: compute. Equations: solve.", font_size=34, color=BLUE)
        self.play(Write(sumry), run_time=0.85)
        self.wait(d[9] - 0.85 - 0.35)

        self.play(FadeOut(sumry), run_time=0.35)
        self.wait(0.5)
