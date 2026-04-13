from manim import *

class MultiplicationGroupsScene(Scene):
    D = [7.20, 4.94, 4.80, 5.74, 8.71, 6.58, 5.11]

    def construct(self):
        d = self.D

        title = Text("Multiplication", font_size=48, color=BLUE)
        sub = Text("Repeated Groups", font_size=28, color=GREY_B).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(sub), run_time=3.0)
        eq = MathTex(r"3 \times 4 = 3 \text{ groups of } 4", font_size=32, color=YELLOW).next_to(sub, DOWN, buff=0.5)
        self.play(Write(eq), run_time=2.0)
        self.wait(d[0] - 5.0)
        self.play(FadeOut(title), FadeOut(sub), FadeOut(eq), run_time=0.5)

        # seg_01: "One group of four dots."
        g1 = VGroup(*[Dot(radius=0.15, color=BLUE) for _ in range(4)]).arrange(RIGHT, buff=0.3).shift(UP * 1.5)
        g1_label = Text("Group 1", font_size=22, color=BLUE).next_to(g1, LEFT, buff=0.3)
        self.play(FadeIn(g1), FadeIn(g1_label), run_time=2.0)
        self.wait(d[1] - 2.0)
        self.wait(0.5)

        # seg_02: "Second and third groups."
        g2 = VGroup(*[Dot(radius=0.15, color=GREEN) for _ in range(4)]).arrange(RIGHT, buff=0.3).shift(ORIGIN)
        g2_label = Text("Group 2", font_size=22, color=GREEN).next_to(g2, LEFT, buff=0.3)
        g3 = VGroup(*[Dot(radius=0.15, color=RED) for _ in range(4)]).arrange(RIGHT, buff=0.3).shift(DOWN * 1.5)
        g3_label = Text("Group 3", font_size=22, color=RED).next_to(g3, LEFT, buff=0.3)
        self.play(FadeIn(g2), FadeIn(g2_label), run_time=1.5)
        self.play(FadeIn(g3), FadeIn(g3_label), run_time=1.5)
        self.wait(d[2] - 3.0)

        # seg_03: "Three groups of four = 12."
        result = MathTex(r"3 \times 4 = 12", font_size=40, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(Write(result), run_time=2.0)
        self.wait(d[3] - 2.0)
        self.wait(0.8)

        # seg_04: "Arrange as a grid: 3 rows × 4 columns."
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        grid = VGroup()
        colors = [BLUE, GREEN, RED]
        for r in range(3):
            for c in range(4):
                dot = Dot(radius=0.15, color=colors[r]).move_to(RIGHT * (c - 1.5) * 0.7 + UP * (1 - r) * 0.7)
                grid.add(dot)
        grid_label = Text("3 rows × 4 columns", font_size=26, color=YELLOW).to_edge(UP, buff=0.5)
        self.play(FadeIn(grid, shift=UP * 0.2), FadeIn(grid_label), run_time=3.0)

        area_rect = SurroundingRectangle(grid, color=YELLOW, buff=0.2)
        area_label = MathTex(r"\text{Area} = 12", font_size=30, color=YELLOW).next_to(area_rect, DOWN, buff=0.3)
        self.play(Create(area_rect), Write(area_label), run_time=2.5)
        self.wait(d[4] - 5.5)

        # seg_05: "Rows times columns"
        eq2 = MathTex(r"3 \times 4 = 12", font_size=40, color=GREEN).to_edge(DOWN, buff=0.4)
        self.play(Write(eq2), run_time=2.5)
        self.wait(d[5] - 2.5)
        self.wait(0.6)

        # seg_06: takeaway
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        takeaway = Text("Arrays make multiplication visual", font_size=32, color=BLUE)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.0)
        self.wait(d[6] - 2.6)
        self.play(FadeOut(takeaway), run_time=0.5)
