from manim import *


class MultiplicationJumpsScene(Scene):
    # D[i] ≈ TTS segment i + silence_after (0.65) for A/V alignment
    D = [7.13, 5.11, 5.67, 4.92, 5.21, 5.14, 4.8, 4.87, 5.21, 5.14]

    def construct(self):
        d = self.D
        title = Text("Multiplication as jumps!", font_size=42, color=ORANGE)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.55).to_edge(UP), run_time=0.6)
        nl = NumberLine(
            x_range=[0, 13, 1],
            length=11,
            include_numbers=True,
            font_size=22,
        ).shift(DOWN * 0.35)
        self.play(Create(nl), run_time=1.2)
        self.wait(d[1] - 0.6 - 1.2)

        eq = MathTex(r"3 \times 4", font_size=48, color=YELLOW).next_to(nl, UP, buff=0.45)
        self.play(Write(eq), run_time=0.8)
        self.wait(d[2] - 0.8)

        jump_lbl = Text("Each jump is 4 units long", font_size=30, color=GREEN).to_edge(DOWN)
        self.play(FadeIn(jump_lbl), run_time=0.6)
        self.wait(d[3] - 0.6)

        self.play(FadeOut(jump_lbl), run_time=0.35)
        dot0 = Dot(nl.number_to_point(0), color=RED, radius=0.14)
        lbl0 = Text("Start at 0", font_size=26).next_to(dot0, DOWN, buff=0.2)
        self.play(FadeIn(dot0), FadeIn(lbl0), run_time=0.65)
        self.wait(d[4] - 0.35 - 0.65)

        ar1 = Arrow(
            nl.number_to_point(0),
            nl.number_to_point(4),
            buff=0.12,
            color=BLUE,
            stroke_width=8,
        )
        j1 = Text("Jump 1", font_size=26, color=BLUE).next_to(ar1, UP, buff=0.15)
        self.play(GrowFromCenter(ar1), FadeIn(j1), run_time=0.7)
        dot4 = Dot(nl.number_to_point(4), color=PURPLE, radius=0.14)
        self.play(FadeIn(dot4), run_time=0.55)
        self.wait(d[5] - 0.7 - 0.55)

        self.play(FadeOut(j1), FadeOut(ar1), run_time=0.45)
        ar2 = Arrow(
            nl.number_to_point(4),
            nl.number_to_point(8),
            buff=0.12,
            color=GREEN,
            stroke_width=8,
        )
        j2 = Text("Jump 2", font_size=26, color=GREEN).next_to(ar2, UP, buff=0.15)
        self.play(GrowFromCenter(ar2), FadeIn(j2), run_time=0.7)
        dot8 = Dot(nl.number_to_point(8), color=PURPLE, radius=0.14)
        self.play(FadeIn(dot8), run_time=0.55)
        self.wait(d[6] - 0.45 - 0.7 - 0.55)

        self.play(FadeOut(j2), FadeOut(ar2), run_time=0.45)
        ar3 = Arrow(
            nl.number_to_point(8),
            nl.number_to_point(12),
            buff=0.12,
            color=ORANGE,
            stroke_width=8,
        )
        j3 = Text("Jump 3", font_size=26, color=ORANGE).next_to(ar3, UP, buff=0.15)
        self.play(GrowFromCenter(ar3), FadeIn(j3), run_time=0.7)
        dot12 = Dot(nl.number_to_point(12), color=GOLD, radius=0.16)
        self.play(FadeIn(dot12), run_time=0.55)
        self.wait(d[7] - 0.45 - 0.7 - 0.55)

        self.play(FadeOut(j3), FadeOut(ar3), run_time=0.45)
        hops = VGroup(dot0, dot4, dot8, dot12)
        box = SurroundingRectangle(hops, color=YELLOW, buff=0.15)
        recap = Text("3 jumps of 4 units → 12", font_size=30, color=YELLOW).to_edge(DOWN)
        self.play(Create(box), FadeIn(recap), run_time=0.85)
        self.wait(d[8] - 0.45 - 0.85)

        self.play(FadeOut(recap), FadeOut(box), run_time=0.4)
        result = MathTex(r"3 \times 4 = 12", font_size=44, color=GOLD).next_to(title, DOWN, buff=0.12)
        extra = Text("Hopping makes it click!", font_size=30, color=BLUE).next_to(result, DOWN, buff=0.22)
        self.play(ReplacementTransform(eq, result), FadeIn(extra), run_time=1.0)
        self.wait(d[9] - 0.4 - 1.0)

        self.play(
            FadeOut(extra),
            FadeOut(title),
            FadeOut(result),
            FadeOut(nl),
            FadeOut(lbl0),
            FadeOut(dot0),
            FadeOut(dot4),
            FadeOut(dot8),
            FadeOut(dot12),
            run_time=0.5,
        )
        self.wait(0.5)
