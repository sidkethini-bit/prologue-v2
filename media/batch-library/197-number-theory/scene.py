from manim import *


class PrologueScene197(Scene):
    D = [5.72, 5.72, 5.72, 6.08, 5.72, 5.76, 5.72, 5.72, 5.72, 5.72]

    def construct(self):
        d = self.D
        lines = ["Fermat's little theorem says a to the p minus one is one modulo a prime p.", 'Think of multiplying on a clock with p hours when a is not divisible by p.', 'Each nonzero residue permutes when you multiply by a fixed a.', 'Multiplying all nonzero residues together pairs into copies of a to the p minus one.', 'That product must match the factorial modulo p up to rearrangement.', 'The wheel spins to suggest cyclic modular motion without drawing every power.', 'Primes force every nonzero element to have a multiplicative inverse.', 'This exponent shortcut powers primality tests and cryptography ideas.', 'Remember the hypothesis fails when the modulus is composite.', 'Little theorems like this compress huge modular calculations.']

        nl = NumberLine(
            x_range=[0, 22, 1],
            length=6.0,
            include_numbers=True,
            font_size=22,
            color=BLUE,
        ).shift(DOWN * 1.5 + LEFT * 0.1)

        nums = VGroup()
        for n in range(2, 38):
            t = Text(str(n), font_size=14, color=WHITE)
            nums.add(t)
        nums.arrange_in_grid(rows=6, cols=6, buff=(0.18, 0.14)).shift(LEFT * 2.3 + UP * 0.08)

        a_rect = Rectangle(width=3.0, height=1.85, color=BLUE, stroke_width=2).shift(LEFT * 2.3 + UP * 0.08)
        b_rect = Rectangle(width=1.85, height=1.1, color=GREEN, stroke_width=2).next_to(a_rect, RIGHT, buff=0.12)

        wheel = Circle(radius=1.0, color=YELLOW, stroke_width=2).shift(LEFT * 2.25 + DOWN * 0.02)
        spoke = Arrow(wheel.get_center(), wheel.get_center() + RIGHT * 0.85, buff=0, color=RED)

        grid_pt = Dot(LEFT * 1.95 + DOWN * 0.32, color=GREEN)
        grid_pt2 = Dot(LEFT * 1.15 + DOWN * 0.32, color=TEAL)
        grid_pt3 = Dot(LEFT * 0.45 + DOWN * 0.32, color=GOLD)

        phi_arc = Arc(radius=0.85, start_angle=0, angle=PI / 2, color=MAROON).shift(LEFT * 2.25 + DOWN * 0.02)

        bar_a = Rectangle(width=2.4, height=0.55, color=TEAL, fill_opacity=0.4, stroke_width=1).shift(LEFT * 0.2 + UP * 0.55)
        bar_b = Rectangle(width=1.6, height=0.55, color=PURPLE, fill_opacity=0.4, stroke_width=1).next_to(bar_a, DOWN, buff=0.15)

        prime_stack = VGroup(
            Text("2", font_size=28, color=GREEN),
            Text("×", font_size=28, color=WHITE),
            Text("3", font_size=28, color=GREEN),
            Text("×", font_size=28, color=WHITE),
            Text("5", font_size=28, color=GREEN),
        ).arrange(RIGHT, buff=0.12).shift(RIGHT * 1.85 + UP * 0.35)

        mod_label = MathTex(r"a^{p-1} \equiv 1 \pmod p", font_size=32, color=GOLD).shift(RIGHT * 1.9 + DOWN * 0.15)

        crt_a = Rectangle(width=1.1, height=1.4, color=BLUE, stroke_width=2).shift(RIGHT * 1.35 + UP * 0.2)
        crt_b = Rectangle(width=1.1, height=1.4, color=TEAL, stroke_width=2).next_to(crt_a, RIGHT, buff=0.1)

        rsa_box = SurroundingRectangle(
            VGroup(MathTex(r"c = m^e \bmod n", font_size=28), MathTex(r"m = c^d \bmod n", font_size=28).shift(DOWN * 0.45)),
            color=GOLD,
            buff=0.18,
        ).shift(RIGHT * 1.85 + DOWN * 0.35)

        title_m = Text("Fermat's little theorem", font_size=38, color=GOLD).to_edge(UP)
        cap = Text(lines[0], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)

        self.play(Write(title_m), run_time=0.5)
        self.play(Create(nl), run_time=0.55)
        self.play(FadeIn(nums), FadeIn(cap), FadeIn(mod_label), run_time=0.55)
        self.wait(max(0, d[0] - 1.6))
        nxt = Text(lines[1], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), Rotate(spoke, angle=2.5, about_point=wheel.get_center()), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[1] - 0.55))
        nxt = Text(lines[2], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), Indicate(wheel, scale_factor=1.03), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[2] - 0.55))
        nxt = Text(lines[3], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), Create(phi_arc), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[3] - 0.55))
        nxt = Text(lines[4], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), FadeIn(grid_pt), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[4] - 0.55))
        nxt = Text(lines[5], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), Indicate(mod_label, scale_factor=1.04), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[5] - 0.55))
        nxt = Text(lines[6], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), FadeIn(grid_pt2), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[6] - 0.55))
        nxt = Text(lines[7], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), Rotate(spoke, angle=-1.8, about_point=wheel.get_center()), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[7] - 0.55))
        nxt = Text(lines[8], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), Indicate(nums, scale_factor=1.02), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[8] - 0.55))
        nxt = Text(lines[9], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), Indicate(wheel, scale_factor=1.04), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[9] - 0.55))
        self.wait(0.5)
