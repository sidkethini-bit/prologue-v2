from manim import *

class PrimeNumbersScene(Scene):
    D = [7.08, 5.47, 8.35, 7.70, 8.33, 7.85, 10.68, 8.69, 6.36]

    def construct(self):
        d = self.D

        # seg_00: "A prime number has exactly two factors …"
        title = Text("Prime Numbers", font_size=48, color=BLUE)
        sub = Text("The atoms of arithmetic", font_size=28, color=GREY_B).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(sub), run_time=3.0)
        self.wait(d[0] - 3.0)
        self.play(FadeOut(title), FadeOut(sub), run_time=0.5)

        # seg_01: "Numbers 2 through 20."
        nums = VGroup()
        for n in range(2, 21):
            t = MathTex(str(n), font_size=30)
            nums.add(t)
        nums.arrange_in_grid(rows=2, buff=0.4).shift(UP * 0.5)
        self.play(FadeIn(nums, shift=UP * 0.2), run_time=2.5)
        self.wait(d[1] - 2.5)

        # seg_02: "Two is prime. Three is prime. Four is not."
        primes_set = {2, 3, 5, 7, 11, 13, 17, 19}
        for i, n in enumerate(range(2, 6)):
            if n in primes_set:
                self.play(nums[i].animate.set_color(GREEN), run_time=0.8)
            else:
                cross = Cross(stroke_color=RED, stroke_width=3).scale(0.25).move_to(nums[i])
                self.play(Create(cross), nums[i].animate.set_color(RED_A), run_time=0.8)
        self.wait(d[2] - 3.2)

        # seg_03: "Sieve of Eratosthenes"
        sieve_label = Text("Sieve of Eratosthenes", font_size=30, color=YELLOW).to_edge(UP, buff=0.3)
        self.play(FadeIn(sieve_label), run_time=1.5)
        self.wait(d[3] - 1.5)
        self.wait(0.6)

        # seg_04: "Cross out multiples …"
        composites = {4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20}
        for i, n in enumerate(range(2, 21)):
            if n in composites and nums[i].get_color() != RED_A:
                self.play(nums[i].animate.set_color(RED_A).set_opacity(0.3), run_time=0.3)
        self.wait(d[4] - len(composites) * 0.3)

        # seg_05: "What's left are the primes …"
        for i, n in enumerate(range(2, 21)):
            if n in primes_set:
                self.play(nums[i].animate.set_color(GREEN).scale(1.15), run_time=0.25)
        prime_list = Text("Primes: 2, 3, 5, 7, 11, 13, 17, 19", font_size=24, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(prime_list), run_time=1.5)
        self.wait(d[5] - len(primes_set) * 0.25 - 1.5)

        # transition
        self.wait(0.8)

        # seg_06: "Factor trees. Take 12."
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        ft_title = Text("Factor Tree: 12", font_size=34, color=YELLOW).to_edge(UP, buff=0.4)
        n12 = MathTex("12", font_size=38, color=WHITE).shift(UP * 1.5)
        n2a = MathTex("2", font_size=34, color=GREEN).shift(LEFT * 1.5)
        n6 = MathTex("6", font_size=34, color=WHITE).shift(RIGHT * 1.5)
        n2b = MathTex("2", font_size=34, color=GREEN).shift(RIGHT * 0.5 + DOWN * 1.5)
        n3 = MathTex("3", font_size=34, color=GREEN).shift(RIGHT * 2.5 + DOWN * 1.5)

        line1 = Line(n12.get_bottom(), n2a.get_top(), color=GREY, stroke_width=1.5)
        line2 = Line(n12.get_bottom(), n6.get_top(), color=GREY, stroke_width=1.5)
        line3 = Line(n6.get_bottom(), n2b.get_top(), color=GREY, stroke_width=1.5)
        line4 = Line(n6.get_bottom(), n3.get_top(), color=GREY, stroke_width=1.5)

        self.play(Write(ft_title), Write(n12), run_time=2.0)
        self.play(Create(line1), Create(line2), Write(n2a), Write(n6), run_time=2.5)
        self.play(Create(line3), Create(line4), Write(n2b), Write(n3), run_time=2.5)
        self.wait(d[6] - 7.0)

        # seg_07: "Leaves are prime factors: 2, 2, 3."
        self.wait(0.6)
        factorization = MathTex(r"12 = 2^2 \times 3", font_size=36, color=GREEN).to_edge(DOWN, buff=0.6)
        self.play(
            Indicate(n2a, color=GREEN), Indicate(n2b, color=GREEN), Indicate(n3, color=GREEN),
            run_time=2.0,
        )
        self.play(Write(factorization), run_time=2.5)
        self.wait(d[7] - 5.1)

        # seg_08: "Prime numbers are the atoms of arithmetic."
        self.wait(0.6)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        takeaway = Text("Primes: the atoms of arithmetic", font_size=34, color=BLUE)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.0)
        self.wait(d[8] - 3.2)

        self.play(FadeOut(takeaway), run_time=0.5)
        self.wait(0.3)
