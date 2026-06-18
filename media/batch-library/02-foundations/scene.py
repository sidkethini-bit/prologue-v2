from manim import *
import numpy as np

class FunctionMappingWithArrowsScene(Scene):
    def construct(self):
        def edge_point(mob, direction):
            return mob.get_center() + direction * np.array([mob.width / 2, mob.height / 2, 0])

        def bottom_caption(text, color=WHITE):
            cap = Text(text, font_size=24, color=color)
            cap.to_edge(DOWN)
            return cap

        def mini_diagram(center_x, scale=0.85):
            left = RoundedRectangle(width=1.2, height=1.8, corner_radius=0.15, color=BLUE, stroke_width=3)
            right = RoundedRectangle(width=1.2, height=1.8, corner_radius=0.15, color=GREEN, stroke_width=3)
            left.move_to(np.array([center_x - 1.1, 0, 0]))
            right.move_to(np.array([center_x + 1.1, 0, 0]))
            return VGroup(left, right).scale(scale)

        # ACT 1
        title = Text("Functions map inputs to outputs", font_size=42, color=WHITE)
        title.move_to(UP * 3.2)
        left_box = RoundedRectangle(width=2.8, height=3.8, corner_radius=0.2, color=BLUE, stroke_width=3)
        right_box = RoundedRectangle(width=2.8, height=3.8, corner_radius=0.2, color=GREEN, stroke_width=3)
        left_box.move_to(LEFT * 3)
        right_box.move_to(RIGHT * 3)
        inputs_label = Text("Inputs", font_size=34, color=BLUE).next_to(left_box, UP, buff=0.3)
        outputs_label = Text("Outputs", font_size=34, color=GREEN).next_to(right_box, UP, buff=0.3)

        left_vals = ["1", "2", "3"]
        right_vals = ["2", "4", "6"]
        left_ys = [1.1, 0, -1.1]
        right_ys = [1.1, 0, -1.1]
        left_nums = VGroup(*[Text(v, font_size=32, color=WHITE).move_to(np.array([-3, y, 0])) for v, y in zip(left_vals, left_ys)])
        right_nums = VGroup(*[Text(v, font_size=32, color=WHITE).move_to(np.array([3, y, 0])) for v, y in zip(right_vals, right_ys)])
        rule_caption = bottom_caption("A function is a rule", YELLOW)

        self.play(FadeIn(title, shift=DOWN))
        self.wait(1)
        self.play(Create(left_box), Create(right_box))
        self.wait(1)
        self.play(Write(inputs_label), Write(outputs_label))
        self.wait(1)
        self.play(FadeIn(left_nums, lag_ratio=0.2), FadeIn(right_nums, lag_ratio=0.2))
        self.wait(1)
        self.play(Write(rule_caption))
        self.wait(3)

        # ACT 2
        self.play(FadeOut(title))
        self.wait(1)
        function_rule = Text("f(x)=2x", font_size=36, color=YELLOW)
        function_rule.to_edge(UP)
        self.play(Write(function_rule))
        self.wait(1)

        arrows = []
        map_labels = []
        pairs = [(0, 0, "1 maps to 2"), (1, 1, "2 maps to 4"), (2, 2, "3 maps to 6")]
        label_xs = [-2.2, 0, 2.2]
        current_caption = rule_caption
        for k, (li, ri, txt) in enumerate(pairs):
            new_cap = bottom_caption(txt, YELLOW)
            if k == 0:
                self.play(FadeOut(current_caption))
            else:
                self.play(FadeOut(current_caption))
            current_caption = new_cap
            self.play(Indicate(left_nums[li], color=BLUE), Indicate(right_nums[ri], color=GREEN))
            self.wait(1)
            start = left_nums[li].get_right() + RIGHT * 0.15
            end = right_nums[ri].get_left() + LEFT * 0.15
            arrow = Arrow(start=start, end=end, buff=0.15, color=YELLOW, stroke_width=5)
            label = Text(txt, font_size=24, color=YELLOW).move_to(np.array([label_xs[k], -2.8, 0]))
            arrows.append(arrow)
            map_labels.append(label)
            self.play(GrowArrow(arrow), Write(label), Write(current_caption))
            self.wait(2)
        arrows_group = VGroup(*arrows)
        map_labels_group = VGroup(*map_labels)
        self.play(FadeOut(current_caption))
        arrows_caption = bottom_caption("The arrows show each assignment", WHITE)
        self.play(Write(arrows_caption))
        self.wait(3)

        # ACT 3
        self.play(FadeOut(arrows_caption))
        left_brace = Brace(left_box, LEFT, color=BLUE)
        right_brace = Brace(right_box, RIGHT, color=GREEN)
        domain_label = Text("Domain", font_size=30, color=BLUE).next_to(left_brace, LEFT, buff=0.3)
        codomain_label = Text("Codomain", font_size=30, color=GREEN).next_to(right_brace, RIGHT, buff=0.3)
        domain_set = Text("{1,2,3}", font_size=28, color=BLUE).next_to(left_box, DOWN, buff=0.35)
        codomain_set = Text("{2,4,6}", font_size=28, color=GREEN).next_to(right_box, DOWN, buff=0.35)
        reading_caption = bottom_caption("Read arrows left to right", WHITE)

        self.play(Create(left_brace), Write(domain_label), Write(domain_set))
        self.wait(2)
        self.play(Create(right_brace), Write(codomain_label), Write(codomain_set))
        self.wait(2)
        for ar in arrows:
            self.play(Flash(ar, color=YELLOW, flash_radius=0.3), run_time=0.5)
        self.play(Write(reading_caption))
        self.wait(3)

        # ACT 4
        self.play(FadeOut(map_labels_group), FadeOut(reading_caption), FadeOut(left_brace), FadeOut(right_brace), FadeOut(domain_label), FadeOut(codomain_label), FadeOut(domain_set), FadeOut(codomain_set), FadeOut(arrows_group), FadeOut(left_nums), FadeOut(right_nums))
        self.wait(1)
        new_rule = Text("g(x)=x²", font_size=36, color=YELLOW).to_edge(UP)
        self.play(Transform(function_rule, new_rule))
        self.wait(1)
        neg2 = Text("-2", font_size=32, color=WHITE).move_to(np.array([-3, 1.2, 0]))
        pos2 = Text("2", font_size=32, color=WHITE).move_to(np.array([-3, -1.2, 0]))
        out4 = Text("4", font_size=32, color=WHITE).move_to(np.array([3, 0, 0]))
        shared_group = VGroup(neg2, pos2, out4)
        self.play(FadeIn(shared_group))
        self.wait(1)
        s1 = neg2.get_right() + RIGHT * 0.15
        s2 = pos2.get_right() + RIGHT * 0.15
        e1 = out4.get_left() + LEFT * 0.15 + UP * 0.08
        e2 = out4.get_left() + LEFT * 0.15 + DOWN * 0.08
        shared_arrow_1 = Arrow(start=s1, end=e1, buff=0.15, color=ORANGE, stroke_width=5)
        shared_arrow_2 = Arrow(start=s2, end=e2, buff=0.15, color=ORANGE, stroke_width=5)
        shared_output_caption = bottom_caption("Different inputs can share an output", ORANGE)
        self.play(GrowArrow(shared_arrow_1))
        self.wait(1)
        self.play(GrowArrow(shared_arrow_2))
        self.wait(1)
        self.play(Indicate(out4, color=GREEN), Write(shared_output_caption))
        self.wait(3)

        # ACT 5
        self.play(FadeOut(shared_output_caption), FadeOut(shared_group), FadeOut(shared_arrow_1), FadeOut(shared_arrow_2), FadeOut(function_rule), FadeOut(inputs_label), FadeOut(outputs_label), FadeOut(left_box), FadeOut(right_box))
        self.wait(1)

        valid_boxes = mini_diagram(-3.2)
        invalid_boxes = mini_diagram(3.2)
        valid_label = Text("Valid", font_size=34, color=GREEN).move_to(np.array([-3.2, 2.8, 0]))
        invalid_label = Text("Invalid", font_size=34, color=RED).move_to(np.array([3.2, 2.8, 0]))

        valid_input = Text("5", font_size=28, color=WHITE).move_to(np.array([-4.3, 0, 0]))
        valid_output = Text("10", font_size=28, color=WHITE).move_to(np.array([-2.1, 0, 0]))
        valid_arrow = Arrow(start=valid_input.get_right() + RIGHT * 0.1, end=valid_output.get_left() + LEFT * 0.1, buff=0.12, color=GREEN, stroke_width=5)

        invalid_input = Text("5", font_size=28, color=WHITE).move_to(np.array([2.1, 0, 0]))
        invalid_output1 = Text("10", font_size=28, color=WHITE).move_to(np.array([4.3, 0.6, 0]))
        invalid_output2 = Text("12", font_size=28, color=WHITE).move_to(np.array([4.3, -0.6, 0]))
        invalid_arrow_1 = Arrow(start=invalid_input.get_right() + RIGHT * 0.1, end=invalid_output1.get_left() + LEFT * 0.1, buff=0.12, color=RED, stroke_width=5)
        invalid_arrow_2 = Arrow(start=invalid_input.get_right() + RIGHT * 0.1, end=invalid_output2.get_left() + LEFT * 0.1, buff=0.12, color=RED, stroke_width=5)
        final_rule_caption = bottom_caption("Each input must have exactly one output", YELLOW)

        self.play(FadeIn(valid_boxes, shift=LEFT), FadeIn(invalid_boxes, shift=RIGHT))
        self.wait(1)
        self.play(Write(valid_label), Write(invalid_label))
        self.wait(1)
        self.play(FadeIn(valid_input), FadeIn(valid_output), FadeIn(invalid_input), FadeIn(invalid_output1), FadeIn(invalid_output2))
        self.wait(1)
        self.play(GrowArrow(valid_arrow))
        self.wait(1)
        self.play(GrowArrow(invalid_arrow_1), GrowArrow(invalid_arrow_2))
        self.wait(1)
        self.play(Circumscribe(invalid_input, color=RED), Write(final_rule_caption))
        self.wait(3)

        key_header = Text("Key Takeaway:", font_size=34, color=GOLD).move_to(UP * 3.1)
        summary = Text("A function assigns each input\nexactly one output.", font_size=28, color=WHITE)
        summary.move_to(np.array([0, -2.1, 0]))
        final_formula = Text("one input → one output", font_size=32, color=YELLOW).move_to(np.array([0, -0.9, 0]))
        self.play(Write(key_header), Write(summary))
        self.wait(3)
        self.play(Write(final_formula))
        self.wait(5)