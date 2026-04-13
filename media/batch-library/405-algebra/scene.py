from manim import *


class LogChangeOfBaseScene(Scene):
    D = [6.72, 6.42, 5.9, 7.32, 5.97, 5.97, 5.15, 6.65, 6.8, 6.8]

    def construct(self):
        d = self.D
        fs = 34

        h = Text("Change of base for logarithms", font_size=fs + 2)
        self.play(Write(h), run_time=0.7)
        self.wait(d[0] - 0.7)

        self.play(FadeOut(h), run_time=0.55)
        f = MathTex(
            r"\log_b(a) = \frac{\log_k(a)}{\log_k(b)}",
            font_size=fs + 8,
        )
        self.play(Write(f), run_time=0.85)
        self.wait(d[1] - 0.85 - 0.55)

        self.play(f.animate.scale(0.85).to_edge(UP), run_time=0.65)
        ktxt = Text("Pick k = 10 or k = e (ln) on a calculator", font_size=28)
        ktxt.next_to(f, DOWN, buff=0.55)
        self.play(FadeIn(ktxt), run_time=0.65)
        self.wait(d[2] - 0.65 - 0.65)

        self.play(FadeOut(ktxt), run_time=0.55)
        ex = MathTex(
            r"\log_2(8) = \frac{\ln 8}{\ln 2}",
            font_size=fs + 6,
        )
        self.play(Write(ex), run_time=0.85)
        self.wait(d[3] - 0.85 - 0.55)

        num = MathTex(r"\ln 8 \approx 2.079", font_size=fs + 4).shift(LEFT * 2.2 + DOWN * 0.4)
        self.play(Write(num), run_time=0.65)
        self.wait(d[4] - 0.65 - 0.55)

        den = MathTex(r"\ln 2 \approx 0.693", font_size=fs + 4).shift(RIGHT * 2.2 + DOWN * 0.4)
        self.play(Write(den), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.55)

        quo = MathTex(r"\frac{2.079}{0.693} = 3", font_size=fs + 10).next_to(ex, DOWN, buff=0.65)
        chk = MathTex(r"2^3 = 8", font_size=fs + 4).next_to(quo, DOWN, buff=0.35)
        self.play(Write(quo), run_time=0.55)
        self.play(FadeIn(chk), run_time=0.55)
        self.wait(d[6] - 0.55 - 0.55 - 0.55)

        self.play(FadeOut(num), FadeOut(den), FadeOut(quo), FadeOut(chk), run_time=0.55)
        msg = Text("Unfamiliar base → same ratio with familiar logs", font_size=28)
        msg.next_to(ex, DOWN, buff=0.5)
        self.play(FadeIn(msg), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.55)

        self.play(FadeOut(msg), run_time=0.55)
        alt = MathTex(
            r"\log_2(8) = \frac{\log_{10} 8}{\log_{10} 2}",
            font_size=30,
        ).next_to(ex, DOWN, buff=0.45)
        self.play(Write(alt), run_time=0.75)
        self.wait(d[8] - 0.75 - 0.55)

        self.play(FadeOut(alt), run_time=0.55)
        warn = Text("Numerator and denominator must use the same base k", font_size=26, color=YELLOW)
        warn.to_edge(DOWN)
        self.play(Write(warn), run_time=0.75)
        self.wait(d[9] - 0.75 - 0.55)

        self.play(FadeOut(warn), FadeOut(ex), FadeOut(f), run_time=0.55)
        self.wait(0.5)
