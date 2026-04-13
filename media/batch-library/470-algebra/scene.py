from manim import *


class LogSlideRuleScene(Scene):
    D = [7.274, 7.082, 7.874, 7.634, 7.010, 7.250, 7.034, 7.826, 6.818, 6.866]

    def construct(self):
        d = self.D
        title = Text("Slide rule: logs turn × into +", font_size=38, color=GOLD)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.5).to_edge(UP), run_time=0.55)
        base = NumberLine(
            x_range=[0, 6, 1],
            length=10,
            include_numbers=False,
            font_size=24,
        ).shift(DOWN * 0.5)
        tick_lbls = VGroup(
            MathTex(r"1", font_size=30).next_to(base.number_to_point(0), DOWN, buff=0.15),
            MathTex(r"a", font_size=30).next_to(base.number_to_point(2), DOWN, buff=0.15),
            MathTex(r"ab", font_size=30).next_to(base.number_to_point(5), DOWN, buff=0.15),
        )
        self.play(Create(base), FadeIn(tick_lbls), run_time=1.1)
        dist = Text("Distance encodes a logarithm of the marked value", font_size=26, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(dist), run_time=0.7)
        self.wait(d[1] - 0.55 - 1.1 - 0.7)

        self.play(FadeOut(dist), run_time=0.5)
        d1 = Line(base.number_to_point(0), base.number_to_point(2), color=BLUE, stroke_width=8)
        d2 = Line(base.number_to_point(2), base.number_to_point(5), color=RED, stroke_width=8)
        self.play(Create(d1), Create(d2), run_time=1.0)
        slide = Text("Slide lengths so one segment ends where the next begins", font_size=26, color=WHITE).to_edge(DOWN)
        self.play(FadeIn(slide), run_time=0.75)
        self.wait(d[2] - 0.5 - 1.0 - 0.75)

        self.play(FadeOut(slide), run_time=0.5)
        law = MathTex(r"\log(ab)=\log a+\log b", font_size=40, color=YELLOW).shift(UP * 1.5)
        self.play(Write(law), run_time=1.0)
        self.wait(d[3] - 0.5 - 1.0)

        self.play(FadeOut(law), run_time=0.5)
        exp = MathTex(r"10^{\log a}\cdot10^{\log b}=10^{\log a+\log b}", font_size=34, color=GREEN).shift(UP * 1.45)
        self.play(Write(exp), run_time=1.1)
        self.wait(d[4] - 0.5 - 1.1)

        self.play(FadeOut(exp), run_time=0.5)
        sum_ar = Arrow(base.number_to_point(0), base.number_to_point(5), buff=0.08, color=ORANGE, stroke_width=6)
        cap = Text("End-to-end length matches log of the product", font_size=26, color=ORANGE).to_edge(DOWN)
        self.play(GrowFromCenter(sum_ar), FadeIn(cap), run_time=0.95)
        self.wait(d[5] - 0.5 - 0.95)

        self.play(FadeOut(cap), FadeOut(sum_ar), run_time=0.5)
        div = MathTex(r"\log\!\left(\frac{a}{b}\right)=\log a-\log b", font_size=36, color=PURPLE).shift(UP * 1.45)
        self.play(Write(div), run_time=1.0)
        self.wait(d[6] - 0.5 - 1.0)

        self.play(FadeOut(div), run_time=0.5)
        hist = Text("Engineers used slide rules before pocket calculators", font_size=26, color=GRAY).to_edge(DOWN)
        self.play(FadeIn(hist), run_time=0.75)
        self.wait(d[7] - 0.5 - 0.75)

        self.play(FadeOut(hist), run_time=0.5)
        big = Text("Logs compress huge products into lengths you can add", font_size=26, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(big), run_time=0.75)
        self.wait(d[8] - 0.5 - 0.75)

        self.play(FadeOut(big), run_time=0.5)
        fin = Text("Products become sums along the scale — that is the slide rule trick", font_size=24, color=GOLD).to_edge(DOWN)
        self.play(FadeIn(fin), run_time=0.8)
        self.wait(d[9] - 0.5 - 0.8)

        self.play(
            FadeOut(fin),
            FadeOut(d1),
            FadeOut(d2),
            FadeOut(tick_lbls),
            FadeOut(base),
            FadeOut(title),
            run_time=0.5,
        )
        self.wait(0.5)
