from manim import *


class ModularExponentiationScene(Scene):
    D = [6.264, 5.688, 6.096, 5.568, 5.76, 5.472, 6.0, 5.208, 5.592, 5.14]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Modular exponentiation", font_size=36, color=BLUE).to_edge(UP, buff=0.12)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        goal = MathTex("3^{13}", "\\bmod", "7", font_size=42).shift(UP * 0.95)
        self.play(Write(goal), run_time=0.55)
        e += 0.55
        self.wseg(1, e)

        e = 0.0
        bin13 = MathTex("13", "=", "1101_2", font_size=36, color=YELLOW).next_to(goal, DOWN, buff=0.4)
        self.play(Write(bin13), run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        sq = MathTex("3^1", ",", "3^2", ",", "3^4", ",", "3^8", "\\pmod{7}", font_size=30).shift(DOWN * 0.05)
        self.play(Write(sq), run_time=0.55)
        e += 0.55
        self.wseg(3, e)

        e = 0.0
        vals = MathTex("3,", "2,", "4,", "2", font_size=32, color=GREEN).next_to(sq, DOWN, buff=0.32)
        self.play(Write(vals), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        prod = MathTex("2", "\\cdot", "4", "\\cdot", "3", "\\equiv", "3", "\\pmod{7}", font_size=30).shift(DOWN * 1.75)
        self.play(Write(prod), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        self.play(Indicate(bin13, scale_factor=1.05), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        self.play(Indicate(sq, scale_factor=1.04), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(vals, scale_factor=1.05), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("Binary exponent, repeated squaring, selective multiply", font_size=22, color=TEAL).to_edge(DOWN, buff=0.2)
        self.play(FadeIn(fin), run_time=0.55)
        e += 0.55
        self.wseg(9, e)
        self.wait(0.5)
