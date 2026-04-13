from manim import *


class BaseConversionScene(Scene):
    D = [6.57, 4.8, 4.39, 5.48, 5.82, 6.02, 4.05, 4.59, 4.66, 5.45]

    def construct(self):
        d = self.D
        title = Text("Binary · Decimal · Hexadecimal", font_size=36, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=0.9)
        self.wait(d[0] - 0.9)

        h1 = Text("Binary (base 2)", font_size=32, color=YELLOW).shift(UP * 1.35 + LEFT * 3.2)
        h2 = Text("Decimal (base 10)", font_size=32, color=GREEN).shift(UP * 1.35)
        h3 = Text("Hex (base 16)", font_size=32, color=PURPLE).shift(UP * 1.35 + RIGHT * 3.2)
        self.play(FadeIn(h1), FadeIn(h2), FadeIn(h3), run_time=0.85)
        self.wait(d[1] - 0.85)

        bpow = VGroup(*[Text(f"2^{5-k}", font_size=22) for k in range(6)]).arrange(RIGHT, buff=0.28)
        bpow.next_to(h1, DOWN, buff=0.55).shift(LEFT * 0.1)
        self.play(FadeIn(bpow), run_time=0.75)
        self.wait(d[2] - 0.75)

        dpow = VGroup(*[Text(f"10^{k}", font_size=22) for k in range(2, -1, -1)]).arrange(RIGHT, buff=0.45)
        dpow.next_to(h2, DOWN, buff=0.55)
        self.play(FadeIn(dpow), run_time=0.75)
        self.wait(d[3] - 0.75)

        hpow = VGroup(Text("16¹", font_size=22), Text("16⁰", font_size=22)).arrange(RIGHT, buff=0.5)
        hpow.next_to(h3, DOWN, buff=0.55)
        self.play(FadeIn(hpow), run_time=0.75)
        self.wait(d[4] - 0.75)

        same = Text("Same value — different columns", font_size=30).to_edge(DOWN)
        self.play(FadeIn(same), run_time=0.75)
        self.wait(d[5] - 0.75)

        self.play(FadeOut(same), run_time=0.5)
        bits = "101010"
        brow = VGroup()
        cells_b = []
        for j, ch in enumerate(bits):
            cell = Rectangle(width=0.52, height=0.62, color=GRAY, stroke_width=2)
            t = Text(ch, font_size=28, color=WHITE).move_to(cell)
            g = VGroup(cell, t)
            g.shift(LEFT * 2.8 + DOWN * 0.35 + RIGHT * j * 0.58)
            brow.add(g)
            cells_b.append(cell)
        self.play(FadeIn(brow), run_time=0.9)
        for j in [0, 2, 4]:
            self.play(cells_b[j].animate.set_fill(YELLOW, 0.45), run_time=0.5)
        self.wait(d[6] - 0.9 - 1.5 - 0.5)

        drow = VGroup()
        cells_d = []
        for val, lit in [("4", True), ("2", True), ("0", False)]:
            cell = Rectangle(width=0.55, height=0.62, color=GRAY, stroke_width=2)
            if lit:
                cell.set_fill(GREEN, 0.45)
            t = Text(val, font_size=30).move_to(cell)
            cells_d.append(cell)
            drow.add(VGroup(cell, t))
        drow.arrange(RIGHT, buff=0.4).move_to(DOWN * 0.35)
        self.play(FadeIn(drow), run_time=0.85)
        self.wait(d[7] - 0.85)

        hrow = VGroup()
        c16 = Rectangle(width=0.55, height=0.62, color=GRAY, stroke_width=2)
        t2 = Text("2", font_size=30).move_to(c16)
        c0 = Rectangle(width=0.55, height=0.62, color=GRAY, stroke_width=2)
        ta = Text("A", font_size=30).move_to(c0)
        hrow.add(VGroup(c16, t2), VGroup(c0, ta))
        hrow.arrange(RIGHT, buff=0.45).shift(DOWN * 0.35 + RIGHT * 2.9)
        self.play(FadeIn(hrow), run_time=0.85)
        self.play(c0.animate.set_fill(PURPLE, 0.45), run_time=0.55)
        self.wait(d[8] - 0.85 - 0.55)

        cap = MathTex(r"42_{10} = 101010_2 = 2A_{16}", font_size=30).to_edge(DOWN)
        self.play(Write(cap), run_time=1.0)
        self.wait(d[9] - 1.0)

        self.play(FadeOut(cap), run_time=0.5)
        self.wait(0.5)
