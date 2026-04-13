from manim import *


class PowerSeriesRadiusScene(Scene):
    D = [6.94, 7.63, 8.43, 8.55, 7.66, 7.83, 7.37, 7.47, 7.71, 7.06]

    def construct(self):
        d = self.D
        title = Text("Radius of convergence", font_size=42, color=GOLD)
        self.play(Write(title), run_time=0.6)
        self.wait(d[0] - 0.6)

        self.play(title.animate.scale(0.45).to_edge(UP), run_time=0.5)
        ser = MathTex(r"\sum_{n=0}^{\infty} c_n (x-a)^n", font_size=34).shift(UP * 0.9)
        self.play(Write(ser), run_time=0.8)
        self.wait(d[1] - 0.5 - 0.8)

        self.play(ser.animate.scale(0.9).shift(UP * 0.35), run_time=0.5)
        note = Text("Close to a: often converges; far away: may diverge", font_size=26).to_edge(DOWN)
        self.play(FadeIn(note), run_time=0.65)
        self.wait(d[2] - 0.5 - 0.65)

        self.play(FadeOut(note), run_time=0.5)
        Rtex = MathTex(r"|x-a| < R \Rightarrow \text{absolute convergence}", font_size=28).to_edge(DOWN)
        self.play(Write(Rtex), run_time=0.75)
        self.wait(d[3] - 0.5 - 0.75)

        self.play(FadeOut(Rtex), run_time=0.5)
        nl = NumberLine(x_range=[-4, 4, 1], length=10, include_numbers=True, font_size=22).shift(DOWN * 0.35)
        a_dot = Dot(nl.n2p(0), color=YELLOW)
        left = Dot(nl.n2p(-2.2), color=GREEN)
        right = Dot(nl.n2p(2.2), color=GREEN)
        interval = Line(left.get_center(), right.get_center(), color=GREEN, stroke_width=10)
        interval.set_stroke(opacity=0.45)
        self.play(Create(nl), FadeIn(a_dot), GrowFromCenter(interval), FadeIn(left), FadeIn(right), run_time=0.9)
        self.wait(d[4] - 0.5 - 0.9)

        self.play(FadeOut(interval), FadeOut(left), FadeOut(right), run_time=0.5)
        endpt = Text("Check endpoints x = a ± R separately", font_size=26).to_edge(DOWN)
        self.play(FadeIn(endpt), run_time=0.65)
        self.wait(d[5] - 0.5 - 0.65)

        self.play(FadeOut(endpt), run_time=0.5)
        out = Text("Outside |x−a|>R: terms usually fail to decay → diverge", font_size=24).to_edge(DOWN)
        self.play(FadeIn(out), run_time=0.65)
        self.wait(d[6] - 0.5 - 0.65)

        self.play(FadeOut(out), run_time=0.5)
        form = MathTex(r"\frac{1}{R} = \lim \big|c_{n+1}/c_n\big| \ \text{(when limit exists)}", font_size=24).to_edge(DOWN)
        self.play(Write(form), run_time=0.8)
        self.wait(d[7] - 0.5 - 0.8)

        self.play(FadeOut(form), run_time=0.5)
        shade = Text("Shade the safe interval; mark where behavior flips", font_size=26, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(shade), run_time=0.65)
        self.wait(d[8] - 0.5 - 0.65)

        self.play(FadeOut(shade), run_time=0.5)
        geo = Text("Neighborhood of convergence surrounded by divergence", font_size=26).to_edge(DOWN)
        self.play(FadeIn(geo), run_time=0.65)
        self.wait(d[9] - 0.5 - 0.65)

        self.play(FadeOut(title), FadeOut(nl), FadeOut(a_dot), FadeOut(ser), FadeOut(geo), run_time=0.5)
        self.wait(0.5)
