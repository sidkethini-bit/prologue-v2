from manim import *


class SignificantFiguresScene(Scene):
    D = [6.73, 5.83, 5.3, 5.08, 4.25, 3.15, 8.38, 5.6, 6.88, 6.95]

    def construct(self):
        d = self.D
        title = Text("Significant figures", font_size=40, color=BLUE)
        self.play(Write(title), run_time=0.75)
        self.wait(d[0] - 0.75)

        self.play(title.animate.scale(0.5).to_edge(UP), run_time=0.55)
        chars = "0.004050"
        parts = VGroup(*[Text(c, font_size=56) for c in chars]).arrange(RIGHT, buff=0.06)
        self.play(Write(parts), run_time=0.9)
        self.wait(d[1] - 0.55 - 0.9)

        lead = Text("Leading zeros → not significant", font_size=28, color=GRAY).shift(DOWN * 1.2)
        self.play(FadeIn(lead), run_time=0.7)
        self.wait(d[2] - 0.7)

        self.play(FadeOut(lead), run_time=0.45)
        b_lead = SurroundingRectangle(VGroup(*parts[0:4]), color=GRAY, buff=0.12)
        self.play(Create(b_lead), run_time=0.65)
        self.wait(d[3] - 0.45 - 0.65)

        self.play(FadeOut(b_lead), run_time=0.4)
        b_mid = SurroundingRectangle(VGroup(parts[4], parts[5]), color=YELLOW, buff=0.12)
        self.play(Create(b_mid), run_time=0.7)
        self.wait(d[4] - 0.4 - 0.7)

        self.play(FadeOut(b_mid), run_time=0.4)
        b5 = SurroundingRectangle(parts[6], color=GREEN, buff=0.12)
        self.play(Create(b5), run_time=0.6)
        self.wait(d[5] - 0.4 - 0.6)

        self.play(FadeOut(b5), run_time=0.4)
        blast = SurroundingRectangle(parts[7], color=TEAL, buff=0.12)
        self.play(Create(blast), run_time=0.65)
        self.wait(d[6] - 0.4 - 0.65)

        self.play(FadeOut(blast), run_time=0.45)
        cnt = Text("4 significant figures", font_size=36, color=YELLOW).shift(DOWN * 1.15)
        self.play(Write(cnt), run_time=0.75)
        self.wait(d[7] - 0.45 - 0.75)

        self.play(FadeOut(cnt), run_time=0.45)
        trust = Text("Trusted digits + one estimated digit", font_size=28)
        self.play(Write(trust), run_time=0.85)
        self.wait(d[8] - 0.45 - 0.85)

        self.play(FadeOut(trust), run_time=0.45)
        bal = Text("Match digits to instrument precision", font_size=30, color=BLUE)
        self.play(Write(bal), run_time=0.85)
        self.wait(d[9] - 0.45 - 0.85)

        self.play(FadeOut(title), FadeOut(parts), FadeOut(bal), run_time=0.5)
        self.wait(0.5)
