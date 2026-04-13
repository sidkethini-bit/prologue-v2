from manim import *


class DivisionRepeatedSubtractionScene(Scene):
    D = [5.4, 5.33, 5.14, 7.3, 6.99, 6.77, 5.35, 4.92, 5.76, 5.4]

    def construct(self):
        d = self.D
        title = Text("Division: keep subtracting!", font_size=40, color=BLUE)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.48).to_edge(UP), run_time=0.55)
        prob = MathTex(r"12 \div 3 = ?", font_size=48, color=YELLOW).next_to(title, DOWN, buff=0.12)
        self.play(Write(prob), run_time=0.85)
        self.wait(d[1] - 0.55 - 0.85)

        dots = VGroup(*[Dot(radius=0.14, color=interpolate_color(RED, BLUE, i / 11)) for i in range(12)])
        dots.arrange(RIGHT, buff=0.18).shift(DOWN * 0.15)
        num = Text("12", font_size=56, color=WHITE).next_to(dots, UP, buff=0.35)
        self.play(FadeIn(dots), FadeIn(num), run_time=0.7)

        take = VGroup(*dots[-3:])
        br = Brace(take, DOWN, color=GREEN)
        minus = Text("−3", font_size=36, color=GREEN).next_to(br, DOWN, buff=0.08)
        self.play(GrowFromCenter(br), FadeIn(minus), run_time=0.6)
        self.play(FadeOut(take), run_time=0.45)
        for m in take:
            dots.remove(m)
        dots.arrange(RIGHT, buff=0.18).shift(DOWN * 0.15)
        n9 = Text("9", font_size=56, color=WHITE).move_to(num)
        self.play(Transform(num, n9), run_time=0.55)
        self.wait(d[2] - 0.7 - 0.6 - 0.45 - 0.55)

        self.play(FadeOut(br), FadeOut(minus), run_time=0.4)
        take2 = VGroup(*dots[-3:])
        br2 = Brace(take2, DOWN, color=GREEN)
        minus2 = Text("−3", font_size=36, color=GREEN).next_to(br2, DOWN, buff=0.08)
        c2 = Text("Two subtractions", font_size=26, color=GOLD).to_edge(DOWN)
        self.play(GrowFromCenter(br2), FadeIn(minus2), Write(c2), run_time=0.65)
        self.play(FadeOut(take2), run_time=0.45)
        for m in take2:
            dots.remove(m)
        dots.arrange(RIGHT, buff=0.18).shift(DOWN * 0.15)
        n6 = Text("6", font_size=56, color=WHITE).move_to(num)
        self.play(Transform(num, n6), run_time=0.55)
        self.wait(d[3] - 0.4 - 0.65 - 0.45 - 0.55)

        self.play(FadeOut(br2), FadeOut(minus2), FadeOut(c2), run_time=0.4)
        take3 = VGroup(*dots[-3:])
        br3 = Brace(take3, DOWN, color=GREEN)
        minus3 = Text("−3", font_size=36, color=GREEN).next_to(br3, DOWN, buff=0.08)
        c3 = Text("Three subtractions", font_size=26, color=GOLD).to_edge(DOWN)
        self.play(GrowFromCenter(br3), FadeIn(minus3), Write(c3), run_time=0.65)
        self.play(FadeOut(take3), run_time=0.45)
        for m in take3:
            dots.remove(m)
        dots.arrange(RIGHT, buff=0.18).shift(DOWN * 0.15)
        n3 = Text("3", font_size=56, color=WHITE).move_to(num)
        self.play(Transform(num, n3), run_time=0.55)
        self.wait(d[4] - 0.4 - 0.65 - 0.45 - 0.55)

        self.play(FadeOut(br3), FadeOut(minus3), FadeOut(c3), run_time=0.4)
        take4 = VGroup(*dots)
        br4 = Brace(take4, DOWN, color=GREEN)
        minus4 = Text("−3", font_size=36, color=GREEN).next_to(br4, DOWN, buff=0.08)
        c4 = Text("Four subtractions", font_size=26, color=GOLD).to_edge(DOWN)
        self.play(GrowFromCenter(br4), FadeIn(minus4), Write(c4), run_time=0.65)
        self.play(FadeOut(take4), run_time=0.45)
        for m in take4:
            dots.remove(m)
        n0 = Text("0", font_size=56, color=WHITE).move_to(num)
        self.play(Transform(num, n0), run_time=0.55)
        self.wait(d[5] - 0.4 - 0.65 - 0.45 - 0.55)

        self.play(FadeOut(br4), FadeOut(minus4), FadeOut(c4), run_time=0.4)
        note = Text("Four groups of three were removed", font_size=30, color=TEAL).to_edge(DOWN)
        self.play(Write(note), run_time=0.7)
        self.wait(d[6] - 0.7 - 0.4)

        self.play(FadeOut(note), run_time=0.35)
        zero_glow = Text("We landed on zero!", font_size=32, color=GREEN).to_edge(DOWN)
        self.play(FadeIn(zero_glow), run_time=0.55)
        self.wait(d[7] - 0.35 - 0.55)

        self.play(FadeOut(zero_glow), run_time=0.35)
        ans = MathTex(r"12 \div 3 = 4", font_size=44, color=GOLD).next_to(prob, DOWN, buff=0.4)
        self.play(Write(ans), run_time=0.85)
        self.wait(d[8] - 0.85 - 0.35)

        fin = Text("Same number, subtracted over and over!", font_size=28, color=PURPLE).to_edge(DOWN)
        self.play(FadeIn(fin), run_time=0.6)
        self.wait(d[9] - 0.6)

        self.play(
            FadeOut(fin),
            FadeOut(ans),
            FadeOut(prob),
            FadeOut(num),
            FadeOut(title),
            run_time=0.5,
        )
        self.wait(0.5)
