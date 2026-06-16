from manim import *

class FunctionMappingScene(Scene):
    D = [9.07, 9.0, 9.36, 12.12, 9.64, 11.2, 9.28, 7.94, 10.6, 10.22]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Functions", font_size=44, color=BLUE)
        subtitle = Text("Mapping Inputs to Outputs", font_size=28, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Input set (domain) ---
        header = Text("Domain: The Input Set", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        domain_box = Ellipse(width=2.5, height=3.5, color=YELLOW, stroke_width=3).move_to(LEFT * 3)
        d_lbl = Text("Domain", font_size=26, color=YELLOW).next_to(domain_box, UP, buff=0.2)
        d_elems = VGroup(*[
            MathTex(str(i), font_size=32, color=WHITE).move_to(domain_box.get_center() + UP * (1 - i * 0.8))
            for i in range(1, 4)
        ])
        self.play(Write(header), Create(domain_box), FadeIn(d_lbl))
        self.play(FadeIn(d_elems))
        self.wait(d[1] - 2.5)

        # --- Segment 2: Output set (range) ---
        range_box = Ellipse(width=2.5, height=3.5, color=GREEN, stroke_width=3).move_to(RIGHT * 3)
        r_lbl = Text("Range", font_size=26, color=GREEN).next_to(range_box, UP, buff=0.2)
        r_elems = VGroup(*[
            MathTex(str(i * 2), font_size=32, color=WHITE).move_to(range_box.get_center() + UP * (1 - (i - 1) * 0.8))
            for i in range(1, 4)
        ])
        self.play(Create(range_box), FadeIn(r_lbl))
        self.play(FadeIn(r_elems))
        self.wait(d[2] - 2)

        # --- Segment 3: Arrows mapping ---
        arrows = VGroup()
        for i in range(3):
            arr = Arrow(d_elems[i].get_right(), r_elems[i].get_left(), color=WHITE, buff=0.2, stroke_width=2)
            arrows.add(arr)
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.3))
        self.wait(d[3] - 1.5)

        # --- Segment 4: One input → one output ---
        rule_header = Text("One Input, One Output", font_size=38, color=GREEN).to_edge(UP, buff=0.5)
        rule = Text("Each input maps to exactly\none output", font_size=30, color=WHITE).to_edge(DOWN, buff=0.5)
        self.play(Transform(header, rule_header), Write(rule))
        self.wait(d[4] - 2)
        self.play(FadeOut(rule), FadeOut(header), FadeOut(domain_box), FadeOut(range_box), FadeOut(d_lbl), FadeOut(r_lbl), FadeOut(d_elems), FadeOut(r_elems), FadeOut(arrows))

        # --- Segment 5: f(x) = 2x ---
        header = Text("Example: f(x) = 2x", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        formula = MathTex(r"f(x) = 2x", font_size=48, color=YELLOW)
        mappings = VGroup(
            MathTex(r"f(1) = 2", font_size=36, color=WHITE),
            MathTex(r"f(2) = 4", font_size=36, color=WHITE),
            MathTex(r"f(3) = 6", font_size=36, color=WHITE),
        ).arrange(DOWN, buff=0.3).next_to(formula, DOWN, buff=0.5)
        self.play(Write(header), Write(formula))
        self.play(LaggedStart(*[FadeIn(m) for m in mappings], lag_ratio=0.3))
        self.wait(d[5] - 3)
        self.play(FadeOut(header), FadeOut(formula), FadeOut(mappings))

        # --- Segment 6: Mapping diagram for f(x)=2x ---
        header = Text("Mapping Diagram", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        lbox = Ellipse(width=2, height=3, color=YELLOW, stroke_width=3).move_to(LEFT * 3)
        rbox = Ellipse(width=2, height=3, color=GREEN, stroke_width=3).move_to(RIGHT * 3)
        inputs = VGroup(*[MathTex(str(i), font_size=30, color=WHITE).move_to(lbox.get_center() + UP * (0.8 - (i - 1) * 0.8)) for i in range(1, 4)])
        outputs = VGroup(*[MathTex(str(i * 2), font_size=30, color=WHITE).move_to(rbox.get_center() + UP * (0.8 - (i - 1) * 0.8)) for i in range(1, 4)])
        farrows = VGroup(*[Arrow(inputs[i].get_right(), outputs[i].get_left(), color=YELLOW, buff=0.2, stroke_width=2) for i in range(3)])
        self.play(Write(header), Create(lbox), Create(rbox))
        self.play(FadeIn(inputs), FadeIn(outputs))
        self.play(LaggedStart(*[GrowArrow(a) for a in farrows], lag_ratio=0.2))
        self.wait(d[6] - 3.5)
        self.play(FadeOut(header), FadeOut(lbox), FadeOut(rbox), FadeOut(inputs), FadeOut(outputs), FadeOut(farrows))

        # --- Segment 7: Not a function ---
        header = Text("NOT a Function", font_size=40, color=RED).to_edge(UP, buff=0.5)
        lbox2 = Ellipse(width=2, height=2.5, color=RED, stroke_width=3).move_to(LEFT * 3)
        rbox2 = Ellipse(width=2, height=2.5, color=GREY, stroke_width=3).move_to(RIGHT * 3)
        inp = MathTex("1", font_size=32, color=WHITE).move_to(lbox2)
        out1 = MathTex("2", font_size=32, color=WHITE).move_to(rbox2.get_center() + UP * 0.5)
        out2 = MathTex("5", font_size=32, color=WHITE).move_to(rbox2.get_center() + DOWN * 0.5)
        bad1 = Arrow(inp.get_right(), out1.get_left(), color=RED, buff=0.2, stroke_width=2)
        bad2 = Arrow(inp.get_right(), out2.get_left(), color=RED, buff=0.2, stroke_width=2)
        warning = Text("One input, TWO outputs!", font_size=30, color=RED).to_edge(DOWN, buff=0.5)
        self.play(Write(header), Create(lbox2), Create(rbox2))
        self.play(FadeIn(inp), FadeIn(out1), FadeIn(out2))
        self.play(GrowArrow(bad1), GrowArrow(bad2))
        self.play(Write(warning))
        self.wait(d[7] - 3.5)
        self.play(FadeOut(header), FadeOut(lbox2), FadeOut(rbox2), FadeOut(inp), FadeOut(out1), FadeOut(out2), FadeOut(bad1), FadeOut(bad2), FadeOut(warning))

        # --- Segment 8: Vertical line test ---
        header = Text("The Vertical Line Test", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        desc = Text("If a vertical line crosses the graph\nmore than once, it is NOT a function", font_size=30, color=WHITE)
        self.play(Write(header), FadeIn(desc))
        self.wait(d[8] - 2)
        self.play(FadeOut(header), FadeOut(desc))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("A function maps each input\nto exactly one output", font_size=36, color=GOLD)
        sub = Text("f: Domain -> Range, one arrow per input", font_size=28, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
