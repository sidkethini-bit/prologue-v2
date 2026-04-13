from manim import *
import numpy as np


class GeometricProbabilityScene(Scene):
    D = [6.57, 10.58, 11.66, 14.71, 9.76, 8.97, 7.17, 8.28, 7.56, 7.51] * 10

    def construct(self):
        d = self.D

        title = Text("Geometric Probability", font_size=36, color=GOLD).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        intro = Text("When chance meets area: probability as a ratio of regions.",
                      font_size=24).next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(intro), run_time=0.8)
        self.wait(d[0] - 1.8)

        self.play(FadeOut(intro), run_time=0.3)
        caption1 = Text("Outcomes spread evenly over a region → P = target area / total area.",
                         font_size=22).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(caption1), run_time=0.8)
        self.wait(d[1] - 0.8)

        self.play(FadeOut(caption1), run_time=0.3)
        r = 1.5
        sq = Square(side_length=2 * r, color=WHITE, stroke_width=2).shift(LEFT * 0.5)
        circ = Circle(radius=r, color=YELLOW, stroke_width=2).move_to(sq.get_center())
        circ_fill = circ.copy().set_fill(YELLOW, opacity=0.15).set_stroke(width=0)
        board = VGroup(sq, circ_fill, circ)
        sq_lbl = MathTex("2r", font_size=24).next_to(sq, DOWN, buff=0.1)
        r_line = Line(sq.get_center(), sq.get_center() + RIGHT * r, color=YELLOW, stroke_width=2)
        r_lbl = MathTex("r", font_size=24, color=YELLOW).next_to(r_line, UP, buff=0.08)
        self.play(Create(sq), FadeIn(circ_fill), Create(circ), run_time=1.0)
        self.play(Write(sq_lbl), Create(r_line), Write(r_lbl), run_time=0.8)
        self.wait(d[2] - 1.8)

        formula = MathTex(r"P = \frac{\pi r^2}{(2r)^2} = \frac{\pi}{4} \approx 0.785",
                          font_size=30).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(VGroup(sq_lbl, r_line, r_lbl)), run_time=0.3)
        self.play(Write(formula), run_time=1.2)
        self.wait(d[3] - 1.5)

        self.play(FadeOut(formula), run_time=0.3)
        np.random.seed(42)
        cx, cy = sq.get_center()[0], sq.get_center()[1]
        dots_in, dots_out = VGroup(), VGroup()
        for _ in range(60):
            x = np.random.uniform(cx - r, cx + r)
            y = np.random.uniform(cy - r, cy + r)
            inside = (x - cx)**2 + (y - cy)**2 <= r**2
            dot = Dot(np.array([x, y, 0]), radius=0.04,
                      color=RED if inside else GRAY)
            if inside:
                dots_in.add(dot)
            else:
                dots_out.add(dot)
        all_dots = VGroup(*dots_in, *dots_out)
        caption2 = Text("Red = inside circle, Gray = outside", font_size=22).to_edge(DOWN, buff=0.5)
        self.play(LaggedStart(*[FadeIn(dot, scale=0.5) for dot in all_dots],
                              lag_ratio=0.02), run_time=2.0)
        self.play(FadeIn(caption2), run_time=0.5)
        self.wait(d[4] - 2.5)

        np.random.seed(123)
        extra_dots = VGroup()
        n_in = len(dots_in)
        for _ in range(40):
            x = np.random.uniform(cx - r, cx + r)
            y = np.random.uniform(cy - r, cy + r)
            inside = (x - cx)**2 + (y - cy)**2 <= r**2
            dot = Dot(np.array([x, y, 0]), radius=0.04,
                      color=RED if inside else GRAY)
            extra_dots.add(dot)
            if inside:
                n_in += 1
        self.play(LaggedStart(*[FadeIn(dot, scale=0.5) for dot in extra_dots],
                              lag_ratio=0.03), run_time=1.5)
        self.wait(d[5] - 1.5)

        self.play(FadeOut(caption2), run_time=0.3)
        total = len(all_dots) + len(extra_dots)
        ratio_text = MathTex(rf"\frac{{{n_in}}}{{{total}}} \approx {n_in/total:.3f}",
                             font_size=30).to_edge(DOWN, buff=0.5)
        self.play(Write(ratio_text), run_time=0.8)
        self.wait(d[6] - 0.8)

        compare = MathTex(rf"\text{{Sample}} \approx {n_in/total:.3f} \quad \text{{vs}} \quad \frac{{\pi}}{{4}} \approx 0.785",
                          font_size=28).next_to(ratio_text, UP, buff=0.2)
        self.play(Write(compare), run_time=0.8)
        self.wait(d[7] - 0.8)

        self.play(FadeOut(VGroup(ratio_text, compare)), run_time=0.3)
        converge = Text("More throws → sample ratio converges to the true area ratio.",
                         font_size=22).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(converge), run_time=0.6)
        self.wait(d[8] - 0.6)

        self.play(FadeOut(VGroup(board, all_dots, extra_dots, converge, title)), run_time=0.5)
        kt = Text("Key Takeaway", font_size=36, color=GOLD).to_edge(UP)
        body = Text("Geometric probability = favorable area ÷ total area.",
                     font_size=26).next_to(kt, DOWN, buff=0.5)
        self.play(Write(kt), FadeIn(body), run_time=1.2)
        self.wait(d[9] - 1.2)
        self.wait(5)
