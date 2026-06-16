from manim import *

class IterativeProcessScene(Scene):
    D = [8.35, 11.06, 10.46, 6.45, 9.6, 9.67, 8.44, 9.21, 11.08, 9.96]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Iterative Processes", font_size=44, color=BLUE)
        subtitle = Text("Repeat Until You Converge", font_size=28, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Start with x₀ ---
        header = Text("Start with an Initial Guess", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        x0 = MathTex(r"x_0 = 2.0", font_size=48, color=YELLOW)
        desc = Text("Our starting value", font_size=30, color=WHITE)
        desc.next_to(x0, DOWN, buff=0.5)
        self.play(Write(header), Write(x0))
        self.play(FadeIn(desc))
        self.wait(d[1] - 2.5)
        self.play(FadeOut(header), FadeOut(x0), FadeOut(desc))

        # --- Segment 2: Apply function → x₁ ---
        header = Text("Apply the Function", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        step1 = MathTex(r"x_1 = f(x_0)", font_size=44, color=WHITE)
        val1 = MathTex(r"x_1 = \frac{x_0 + \frac{3}{x_0}}{2} = \frac{2 + 1.5}{2} = 1.75", font_size=34, color=YELLOW)
        val1.next_to(step1, DOWN, buff=0.5)
        self.play(Write(header), Write(step1))
        self.play(Write(val1))
        self.wait(d[2] - 2.5)
        self.play(FadeOut(header), FadeOut(step1), FadeOut(val1))

        # --- Segment 3: Apply again → x₂ ---
        header = Text("Apply Again", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        step2 = MathTex(r"x_2 = f(x_1) = 1.7321...", font_size=40, color=YELLOW)
        step3 = MathTex(r"x_3 = f(x_2) = 1.73205...", font_size=40, color=GREEN)
        step3.next_to(step2, DOWN, buff=0.5)
        self.play(Write(header), Write(step2))
        self.play(Write(step3))
        self.wait(d[3] - 2.5)
        self.play(FadeOut(header), FadeOut(step2), FadeOut(step3))

        # --- Segment 4: Values converging ---
        header = Text("The Values Are Converging!", font_size=38, color=GREEN).to_edge(UP, buff=0.5)
        vals = VGroup(
            MathTex(r"x_0 = 2.000000", font_size=32, color=WHITE),
            MathTex(r"x_1 = 1.750000", font_size=32, color=WHITE),
            MathTex(r"x_2 = 1.732143", font_size=32, color=YELLOW),
            MathTex(r"x_3 = 1.732051", font_size=32, color=YELLOW),
            MathTex(r"x_4 = 1.732051", font_size=32, color=GREEN),
        ).arrange(DOWN, buff=0.3)
        self.play(Write(header))
        self.play(LaggedStart(*[FadeIn(v) for v in vals], lag_ratio=0.3))
        self.wait(d[4] - 3)
        self.play(FadeOut(header), FadeOut(vals))

        # --- Segment 5: Number line visualization ---
        header = Text("On a Number Line", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        nl = NumberLine(x_range=[1.5, 2.2, 0.1], length=10, include_numbers=True, font_size=22)
        nl.shift(DOWN * 0.5)
        pts = [2.0, 1.75, 1.732, 1.7321]
        dots = VGroup()
        colors = [WHITE, YELLOW, YELLOW, GREEN]
        for i, (p, c) in enumerate(zip(pts, colors)):
            dot = Dot(nl.n2p(p), radius=0.08, color=c)
            lbl = MathTex(f"x_{i}", font_size=22, color=c).next_to(dot, UP, buff=0.15)
            dots.add(VGroup(dot, lbl))
        target = DashedLine(nl.n2p(1.7321) + UP * 0.8, nl.n2p(1.7321) + DOWN * 0.3, color=GREEN, stroke_width=2)
        self.play(Write(header), Create(nl))
        self.play(LaggedStart(*[FadeIn(d_item) for d_item in dots], lag_ratio=0.3))
        self.play(Create(target))
        self.wait(d[5] - 3.5)
        self.play(FadeOut(header), FadeOut(nl), FadeOut(dots), FadeOut(target))

        # --- Segment 6: Convergence = fixed point ---
        header = Text("Convergence", font_size=40, color=GREEN).to_edge(UP, buff=0.5)
        desc = Text("When the output equals the input,\nwe've found a fixed point", font_size=32, color=WHITE)
        fp = MathTex(r"f(x^*) = x^*", font_size=48, color=GREEN)
        fp.next_to(desc, DOWN, buff=0.5)
        self.play(Write(header), FadeIn(desc))
        self.play(Write(fp))
        self.wait(d[6] - 2.5)
        self.play(FadeOut(header), FadeOut(desc), FadeOut(fp))

        # --- Segment 7: Result ---
        header = Text("We Found It!", font_size=40, color=GREEN).to_edge(UP, buff=0.5)
        result = MathTex(r"x^* = \sqrt{3} \approx 1.73205", font_size=44, color=GREEN)
        desc = Text("Iteration converged to the square root of 3", font_size=28, color=WHITE)
        desc.next_to(result, DOWN, buff=0.5)
        self.play(Write(header), Write(result))
        self.play(FadeIn(desc))
        self.wait(d[7] - 2.5)
        self.play(FadeOut(header), FadeOut(result), FadeOut(desc))

        # --- Segment 8: Divergence warning ---
        header = Text("Warning: Divergence", font_size=38, color=RED).to_edge(UP, buff=0.5)
        line1 = Text("Not all iterations converge!", font_size=32, color=WHITE)
        line2 = Text("Some values grow without bound", font_size=32, color=RED)
        line2.next_to(line1, DOWN, buff=0.4)
        line3 = Text("Choice of function and starting\npoint matters", font_size=28, color=YELLOW)
        line3.next_to(line2, DOWN, buff=0.4)
        self.play(Write(header))
        self.play(FadeIn(line1), FadeIn(line2))
        self.play(FadeIn(line3))
        self.wait(d[8] - 3)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2), FadeOut(line3))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("Iterative processes repeat a function\nuntil the output stabilizes", font_size=36, color=GOLD)
        sub = Text("Convergence = fixed point, Divergence = no solution", font_size=26, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
