from manim import *

class DivisionPartitionScene(Scene):
    D = [7.13, 6.91, 3.60, 5.95, 6.65, 8.74, 7.01]

    def construct(self):
        d = self.D

        title = Text("Division as Partitioning", font_size=44, color=BLUE)
        eq = MathTex(r"12 \div 3 = ?", font_size=40, color=YELLOW).next_to(title, DOWN, buff=0.4)
        self.play(Write(title), run_time=2.5)
        self.play(Write(eq), run_time=2.0)
        self.wait(d[0] - 4.5)
        self.play(FadeOut(title), FadeOut(eq), run_time=0.5)

        # seg_01: "12 objects"
        objects = VGroup(*[Dot(radius=0.15, color=YELLOW) for _ in range(12)])
        objects.arrange_in_grid(rows=2, cols=6, buff=0.35)
        self.play(FadeIn(objects, shift=UP * 0.2), run_time=2.5)
        self.wait(d[1] - 2.5)
        self.wait(0.5)

        # seg_02: "First four to group 1"
        g1_box = RoundedRectangle(width=2.5, height=2, corner_radius=0.2, color=BLUE, stroke_width=2).shift(LEFT * 4 + DOWN * 1.5)
        g1_label = Text("Group 1", font_size=20, color=BLUE).next_to(g1_box, UP, buff=0.1)
        self.play(Create(g1_box), FadeIn(g1_label), run_time=0.8)
        for i in range(4):
            self.play(objects[i].animate.move_to(g1_box.get_center() + RIGHT * ((i % 2) - 0.5) * 0.5 + UP * ((i // 2) - 0.5) * 0.5).set_color(BLUE), run_time=0.3)
        self.wait(d[2] - 2.0)

        # seg_03: "Groups 2 and 3"
        g2_box = RoundedRectangle(width=2.5, height=2, corner_radius=0.2, color=GREEN, stroke_width=2).shift(DOWN * 1.5)
        g2_label = Text("Group 2", font_size=20, color=GREEN).next_to(g2_box, UP, buff=0.1)
        g3_box = RoundedRectangle(width=2.5, height=2, corner_radius=0.2, color=RED, stroke_width=2).shift(RIGHT * 4 + DOWN * 1.5)
        g3_label = Text("Group 3", font_size=20, color=RED).next_to(g3_box, UP, buff=0.1)
        self.play(Create(g2_box), FadeIn(g2_label), Create(g3_box), FadeIn(g3_label), run_time=0.8)
        for i in range(4, 8):
            j = i - 4
            self.play(objects[i].animate.move_to(g2_box.get_center() + RIGHT * ((j % 2) - 0.5) * 0.5 + UP * ((j // 2) - 0.5) * 0.5).set_color(GREEN), run_time=0.25)
        for i in range(8, 12):
            j = i - 8
            self.play(objects[i].animate.move_to(g3_box.get_center() + RIGHT * ((j % 2) - 0.5) * 0.5 + UP * ((j // 2) - 0.5) * 0.5).set_color(RED), run_time=0.25)
        self.wait(d[3] - 2.8)
        self.wait(0.6)

        # seg_04: "Each group has 4. 12 ÷ 3 = 4."
        result = MathTex(r"12 \div 3 = 4", font_size=42, color=GREEN).to_edge(UP, buff=0.4)
        count_labels = VGroup(
            MathTex("4", font_size=30, color=BLUE).next_to(g1_box, DOWN, buff=0.15),
            MathTex("4", font_size=30, color=GREEN).next_to(g2_box, DOWN, buff=0.15),
            MathTex("4", font_size=30, color=RED).next_to(g3_box, DOWN, buff=0.15),
        )
        self.play(Write(result), FadeIn(count_labels), run_time=3.0)
        self.wait(d[4] - 3.0)

        # seg_05: "Inverse of multiplication."
        inverse = MathTex(r"3 \times 4 = 12 \;\Leftrightarrow\; 12 \div 3 = 4", font_size=32, color=ORANGE).to_edge(DOWN, buff=0.4)
        self.play(Write(inverse), run_time=3.5)
        self.wait(d[5] - 3.5)
        self.wait(0.8)

        # seg_06: takeaway
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
        takeaway = Text("Split, count, and you have your answer", font_size=30, color=BLUE)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=2.5)
        self.wait(d[6] - 3.1)
        self.play(FadeOut(takeaway), run_time=0.5)
