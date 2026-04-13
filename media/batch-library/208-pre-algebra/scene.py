from manim import *


class PrimeTowerGcfLcm208Scene(Scene):
    D = [6.00, 6.22, 6.10, 6.10, 6.48, 6.75, 5.81, 6.29, 6.41, 6.60]

    def construct(self):
        d = self.D

        head = Text("Prime factor towers", font_size=38, weight=BOLD).to_edge(UP)
        self.play(Write(head), run_time=0.65)
        self.wait(d[0] - 0.65)

        self.play(head.animate.scale(0.72).to_edge(UP), run_time=0.5)

        def block(lbl, color):
            r = RoundedRectangle(width=0.85, height=0.52, corner_radius=0.08, color=color, stroke_width=3)
            t = Text(lbl, font_size=28, color=WHITE).move_to(r.get_center())
            return VGroup(r, t)

        t12 = VGroup(block("2", BLUE), block("2", BLUE), block("3", TEAL)).arrange(DOWN, buff=0.1)
        t12.shift(LEFT * 1.8 + DOWN * 0.2)
        lb12 = Text("12", font_size=30).next_to(t12, UP, buff=0.2)
        self.play(FadeIn(lb12), *[FadeIn(t12[i]) for i in range(len(t12))], run_time=0.65)
        self.wait(d[1] - 0.65 - 0.5)

        t18 = VGroup(block("2", BLUE), block("3", TEAL), block("3", TEAL)).arrange(DOWN, buff=0.1)
        t18.shift(RIGHT * 1.8 + DOWN * 0.2)
        lb18 = Text("18", font_size=30).next_to(t18, UP, buff=0.2)
        self.play(FadeIn(lb18), *[FadeIn(t18[i]) for i in range(len(t18))], run_time=0.65)
        self.wait(d[2] - 0.65 - 0.5)

        align = Text("Line up matching primes", font_size=26).to_edge(DOWN)
        self.play(FadeIn(align), run_time=0.5)
        self.wait(d[3] - 0.5 - 0.5)

        self.play(FadeOut(align), run_time=0.5)
        circ2 = Circle(radius=0.35, color=YELLOW, stroke_width=4).move_to(t12[0][0].get_center())
        circ2b = Circle(radius=0.35, color=YELLOW, stroke_width=4).move_to(t18[0][0].get_center())
        circ3 = Circle(radius=0.35, color=YELLOW, stroke_width=4).move_to(t12[2][0].get_center())
        circ3b = Circle(radius=0.35, color=YELLOW, stroke_width=4).move_to(t18[1][0].get_center())
        self.play(Create(circ2), Create(circ2b), run_time=0.5)
        self.play(Create(circ3), Create(circ3b), run_time=0.5)
        self.wait(d[4] - 0.5 - 0.5 - 0.5)

        self.play(FadeOut(circ2), FadeOut(circ2b), FadeOut(circ3), FadeOut(circ3b), run_time=0.5)
        gcf = MathTex(r"\mathrm{GCF} = 2 \times 3 = 6", font_size=34, color=GREEN).to_edge(DOWN)
        self.play(Write(gcf), run_time=0.65)
        self.wait(d[5] - 0.65 - 0.5 - 0.5)

        self.play(FadeOut(gcf), run_time=0.5)
        tall = Text("LCM: take the taller stack for each prime", font_size=26).to_edge(DOWN)
        self.play(FadeIn(tall), run_time=0.5)
        self.wait(d[6] - 0.5 - 0.5)

        self.play(FadeOut(tall), run_time=0.5)
        lcm_form = MathTex(r"2^2 \cdot 3^2 = 36", font_size=36, color=GOLD).to_edge(DOWN)
        self.play(Write(lcm_form), run_time=0.65)
        self.wait(d[7] - 0.65 - 0.5 - 0.5)

        self.play(FadeOut(lcm_form), run_time=0.5)
        cmpn = Text("GCF = overlap, LCM = cover both towers", font_size=28, color=BLUE).to_edge(DOWN)
        self.play(FadeIn(cmpn), run_time=0.5)
        self.wait(d[8] - 0.5 - 0.5)

        self.play(FadeOut(cmpn), run_time=0.5)
        fin = Text("Prime blocks make factors visible", font_size=30, color=PURPLE).to_edge(DOWN)
        self.play(FadeIn(fin), run_time=0.5)
        self.wait(d[9] - 0.5 - 0.5)

        self.play(
            FadeOut(fin),
            FadeOut(t12),
            FadeOut(t18),
            FadeOut(lb12),
            FadeOut(lb18),
            FadeOut(head),
            run_time=0.5,
        )
        self.wait(0.5)
