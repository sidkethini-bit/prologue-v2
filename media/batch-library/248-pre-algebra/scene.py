from manim import *


class UnitRateScene(Scene):
    D = [9.00, 8.28, 10.61, 9.79, 10.59, 9.29, 9.89, 7.80, 9.41, 8.50]

    def construct(self):
        d = self.D

        t0 = Text("Unit rates: per one", font_size=40, color=BLUE)
        self.play(Write(t0), run_time=0.65)
        self.wait(max(0.01, d[0] - 0.65))

        self.play(FadeOut(t0), run_time=0.5)
        r1 = MathTex(r"6\text{ dollars} : 2\text{ lb}", font_size=38, color=YELLOW).shift(UP * 0.4)
        self.play(Write(r1), run_time=0.75)
        self.wait(max(0.01, d[1] - 0.75 - 0.5))

        self.play(FadeOut(r1), run_time=0.5)
        r2 = MathTex(r"\div 2", font_size=40, color=WHITE).shift(UP * 0.5)
        arr = Arrow(UP * 0.1, DOWN * 0.5, buff=0.05, color=GRAY)
        r3 = MathTex(r"3\text{ dollars} : 1\text{ lb}", font_size=38, color=GREEN).shift(DOWN * 0.9)
        self.play(FadeIn(r2), GrowFromCenter(arr), FadeIn(r3), run_time=0.85)
        self.wait(max(0.01, d[2] - 0.85 - 0.5))

        self.play(FadeOut(r2), FadeOut(arr), FadeOut(r3), run_time=0.5)
        per = Text("“Per” means second quantity is 1", font_size=30, color=GOLD).to_edge(UP)
        self.play(FadeIn(per), run_time=0.65)
        self.wait(max(0.01, d[3] - 0.65 - 0.5))

        self.play(FadeOut(per), run_time=0.5)
        deal = Text("Compare deals using price per one item", font_size=28, color=TEAL).to_edge(UP)
        b1 = Rectangle(width=1.2, height=0.8, color=BLUE, fill_opacity=0.4).shift(LEFT * 1.5)
        b2 = Rectangle(width=1.2, height=0.65, color=RED, fill_opacity=0.4).shift(RIGHT * 1.5)
        self.play(FadeIn(deal), FadeIn(b1), FadeIn(b2), run_time=0.75)
        self.wait(max(0.01, d[4] - 0.75 - 0.5))

        self.play(FadeOut(deal), FadeOut(b1), FadeOut(b2), run_time=0.5)
        spd = MathTex(r"150\text{ mi},\ 3\text{ h}\ \Rightarrow\ 50\ \text{mi}/\text{h}", font_size=32, color=ORANGE)
        self.play(Write(spd), run_time=0.85)
        self.wait(max(0.01, d[5] - 0.85 - 0.5))

        self.play(FadeOut(spd), run_time=0.5)
        units = Text("Keep units in the answer — they carry meaning", font_size=26, color=GREEN).to_edge(UP)
        self.play(FadeIn(units), run_time=0.65)
        self.wait(max(0.01, d[6] - 0.65 - 0.5))

        self.play(FadeOut(units), run_time=0.5)
        nl = NumberLine(x_range=[0, 3, 1], length=4.5, include_numbers=True, font_size=24).shift(DOWN * 1.2)
        d1 = Dot(nl.n2p(0.5), color=YELLOW)
        d2 = Dot(nl.n2p(2.5), color=YELLOW)
        self.play(Create(nl), FadeIn(d1), FadeIn(d2), run_time=0.85)
        self.wait(max(0.01, d[7] - 0.85 - 0.5))

        self.play(FadeOut(nl), FadeOut(d1), FadeOut(d2), run_time=0.5)
        disc = Text("Discrete items? Per-one rate still helps planning", font_size=26, color=MAROON).to_edge(UP)
        self.play(FadeIn(disc), run_time=0.65)
        self.wait(max(0.01, d[8] - 0.65 - 0.5))

        self.play(FadeOut(disc), run_time=0.5)
        fin = Text("Divide until the second quantity is 1", font_size=32, color=PURPLE_A)
        self.play(Write(fin), run_time=0.65)
        self.wait(max(0.01, d[9] - 0.65 - 0.5 - 0.55 - 0.5))

        self.play(FadeOut(fin), run_time=0.55)
        self.wait(0.5)
