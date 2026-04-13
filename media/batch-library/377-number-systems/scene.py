from manim import *


class EvenOddPairingScene(Scene):
    D = [5.3, 4.55, 4.55, 4.85, 5.23, 5.0, 4.85, 5.0, 5.9, 4.7]

    def construct(self):
        d = self.D
        title = Text("Even and odd: pairing objects", font_size=34)
        self.play(Write(title), run_time=0.5)
        self.wait(d[0] - 0.5)

        self.play(FadeOut(title), run_time=0.5)
        pair_intro = Text("Pair two at a time", font_size=32)
        self.play(Write(pair_intro), run_time=0.5)
        self.wait(d[1] - 0.5)

        self.play(FadeOut(pair_intro), run_time=0.5)
        even_lbl = Text("Even: pairs with no leftover", font_size=30, color=GREEN)
        even_lbl.to_edge(UP)
        self.play(Write(even_lbl), run_time=0.5)
        self.wait(d[2] - 0.5)

        dots6 = VGroup(*[Dot(radius=0.14, color=BLUE) for _ in range(6)])
        dots6.arrange(RIGHT, buff=0.45).shift(DOWN * 0.2)
        br1 = Brace(VGroup(dots6[0], dots6[1]), DOWN, color=GRAY)
        br2 = Brace(VGroup(dots6[2], dots6[3]), DOWN, color=GRAY)
        br3 = Brace(VGroup(dots6[4], dots6[5]), DOWN, color=GRAY)
        six = MathTex("6", font_size=40).next_to(br2, DOWN, buff=0.35)
        self.play(FadeIn(dots6), run_time=0.5)
        self.play(Create(br1), Create(br2), Create(br3), Write(six), run_time=0.5)
        self.wait(d[3] - 1.0)

        self.play(
            FadeOut(even_lbl), FadeOut(dots6), FadeOut(br1), FadeOut(br2), FadeOut(br3), FadeOut(six),
            run_time=0.5,
        )
        odd_lbl = Text("Odd: one object has no partner", font_size=30, color=RED)
        odd_lbl.to_edge(UP)
        self.play(Write(odd_lbl), run_time=0.5)
        self.wait(d[4] - 0.5)

        dots5 = VGroup(*[Dot(radius=0.14, color=YELLOW) for _ in range(5)])
        dots5.arrange(RIGHT, buff=0.45).shift(DOWN * 0.2)
        b1 = Brace(VGroup(dots5[0], dots5[1]), DOWN, color=GRAY)
        b2 = Brace(VGroup(dots5[2], dots5[3]), DOWN, color=GRAY)
        lone = SurroundingRectangle(dots5[4], color=RED, buff=0.12)
        five = MathTex("5", font_size=40).next_to(b2, DOWN, buff=0.35)
        self.play(FadeIn(dots5), run_time=0.5)
        self.play(Create(b1), Create(b2), Create(lone), Write(five), run_time=0.5)
        self.wait(d[5] - 1.0)

        self.play(
            FadeOut(odd_lbl), FadeOut(dots5), FadeOut(b1), FadeOut(b2), FadeOut(lone), FadeOut(five),
            run_time=0.5,
        )
        ev_form = MathTex(r"\text{even} = 2k", font_size=40, color=GREEN)
        ev_form.to_edge(UP)
        self.play(Write(ev_form), run_time=0.5)
        self.wait(d[6] - 0.5)

        od_form = MathTex(r"\text{odd} = 2k + 1", font_size=40, color=RED)
        od_form.next_to(ev_form, DOWN, buff=0.4)
        self.play(Write(od_form), run_time=0.5)
        self.wait(d[7] - 0.5)

        self.play(FadeOut(ev_form), FadeOut(od_form), run_time=0.5)
        bridge = Text("Pairs show the idea; 2k and 2k+1 say it with algebra", font_size=26)
        self.play(Write(bridge), run_time=0.5)
        self.wait(d[8] - 0.5)

        self.play(FadeOut(bridge), run_time=0.5)
        tip = Text("Quick check: any leftover dot means odd", font_size=30)
        self.play(Write(tip), run_time=0.5)
        self.wait(d[9] - 0.5)

        self.play(FadeOut(tip), run_time=0.5)
        self.wait(0.5)
