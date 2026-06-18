from manim import *

class RelationsVsFunctionsScene(Scene):
    D = [7.41, 8.95, 9.19, 7.53, 9.6, 8.88, 9.69, 9.21, 8.66, 10.08]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Relations vs Functions", font_size=44, color=BLUE)
        subtitle = Text("What Makes a Function Special?", font_size=28, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Relation = any pairing ---
        header = Text("What Is a Relation?", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        desc = Text("A relation is ANY pairing between\nelements of two sets", font_size=32, color=WHITE)
        desc2 = Text("No rules on how many arrows!", font_size=28, color=YELLOW)
        desc2.next_to(desc, DOWN, buff=0.5)
        self.play(Write(header), FadeIn(desc))
        self.play(FadeIn(desc2))
        self.wait(d[1] - 2.5)
        self.play(FadeOut(header), FadeOut(desc), FadeOut(desc2))

        # --- Segment 2: Relation diagram with multiple arrows ---
        header = Text("A Relation (Multiple Arrows OK)", font_size=36, color=BLUE).to_edge(UP, buff=0.5)
        lbox = Ellipse(width=2, height=3, color=YELLOW, stroke_width=3).move_to(LEFT * 3)
        rbox = Ellipse(width=2, height=3, color=GREEN, stroke_width=3).move_to(RIGHT * 3)
        inputs = VGroup(*[
            MathTex(str(i), font_size=30, color=WHITE).move_to(lbox.get_center() + UP * (0.8 - (i - 1) * 0.8))
            for i in range(1, 4)
        ])
        outputs = VGroup(*[
            Text(c, font_size=30, color=WHITE).move_to(rbox.get_center() + UP * (0.8 - i * 0.8))
            for i, c in enumerate(["a", "b", "c"])
        ])
        arrows = VGroup(
            Arrow(inputs[0].get_right(), outputs[0].get_left(), color=WHITE, buff=0.2, stroke_width=2),
            Arrow(inputs[0].get_right(), outputs[1].get_left(), color=YELLOW, buff=0.2, stroke_width=2),
            Arrow(inputs[1].get_right(), outputs[2].get_left(), color=WHITE, buff=0.2, stroke_width=2),
        )
        note = Text("Input 1 maps to TWO outputs", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(Write(header), Create(lbox), Create(rbox))
        self.play(FadeIn(inputs), FadeIn(outputs))
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2))
        self.play(Write(note))
        self.wait(d[2] - 3.5)
        self.play(FadeOut(header), FadeOut(lbox), FadeOut(rbox), FadeOut(inputs), FadeOut(outputs), FadeOut(arrows), FadeOut(note))

        # --- Segment 3: Function = each input exactly one output ---
        header = Text("What Is a Function?", font_size=40, color=GREEN).to_edge(UP, buff=0.5)
        desc = Text("A function is a SPECIAL relation where", font_size=30, color=WHITE)
        desc2 = Text("each input has EXACTLY one output", font_size=32, color=GREEN)
        desc2.next_to(desc, DOWN, buff=0.4)
        self.play(Write(header), FadeIn(desc))
        self.play(FadeIn(desc2))
        self.wait(d[3] - 2.5)
        self.play(FadeOut(header), FadeOut(desc), FadeOut(desc2))

        # --- Segment 4: Valid function diagram ---
        header = Text("Valid Function", font_size=40, color=GREEN).to_edge(UP, buff=0.5)
        lbox = Ellipse(width=2, height=3, color=GREEN, stroke_width=3).move_to(LEFT * 3)
        rbox = Ellipse(width=2, height=3, color=GREEN, stroke_width=3).move_to(RIGHT * 3)
        inputs = VGroup(*[
            MathTex(str(i), font_size=30, color=WHITE).move_to(lbox.get_center() + UP * (0.8 - (i - 1) * 0.8))
            for i in range(1, 4)
        ])
        outputs = VGroup(*[
            Text(c, font_size=30, color=WHITE).move_to(rbox.get_center() + UP * (0.8 - i * 0.8))
            for i, c in enumerate(["a", "b", "c"])
        ])
        good_arrows = VGroup(*[
            Arrow(inputs[i].get_right(), outputs[i].get_left(), color=GREEN, buff=0.2, stroke_width=2)
            for i in range(3)
        ])
        check = Text("One arrow per input", font_size=28, color=GREEN).to_edge(DOWN, buff=0.5)
        self.play(Write(header), Create(lbox), Create(rbox))
        self.play(FadeIn(inputs), FadeIn(outputs))
        self.play(LaggedStart(*[GrowArrow(a) for a in good_arrows], lag_ratio=0.2))
        self.play(Write(check))
        self.wait(d[4] - 3.5)
        self.play(FadeOut(header), FadeOut(lbox), FadeOut(rbox), FadeOut(inputs), FadeOut(outputs), FadeOut(good_arrows), FadeOut(check))

        # --- Segment 5: Invalid function ---
        header = Text("NOT a Function", font_size=40, color=RED).to_edge(UP, buff=0.5)
        lbox = Ellipse(width=2, height=2, color=RED, stroke_width=3).move_to(LEFT * 3)
        rbox = Ellipse(width=2, height=2, color=GREY, stroke_width=3).move_to(RIGHT * 3)
        inp = MathTex("1", font_size=32, color=WHITE).move_to(lbox)
        out1 = Text("a", font_size=32, color=WHITE).move_to(rbox.get_center() + UP * 0.4)
        out2 = Text("b", font_size=32, color=WHITE).move_to(rbox.get_center() + DOWN * 0.4)
        bad1 = Arrow(inp.get_right(), out1.get_left(), color=RED, buff=0.2, stroke_width=2)
        bad2 = Arrow(inp.get_right(), out2.get_left(), color=RED, buff=0.2, stroke_width=2)
        warning = Text("One input, two outputs = FAIL", font_size=30, color=RED).to_edge(DOWN, buff=0.5)
        self.play(Write(header), Create(lbox), Create(rbox))
        self.play(FadeIn(inp), FadeIn(out1), FadeIn(out2))
        self.play(GrowArrow(bad1), GrowArrow(bad2))
        self.play(Write(warning))
        self.wait(d[5] - 3.5)
        self.play(FadeOut(header), FadeOut(lbox), FadeOut(rbox), FadeOut(inp), FadeOut(out1), FadeOut(out2), FadeOut(bad1), FadeOut(bad2), FadeOut(warning))

        # --- Segment 6: Vertical line test ---
        header = Text("Vertical Line Test", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        desc = Text("On a graph, if any vertical line\nhits the curve more than once...", font_size=30, color=WHITE)
        desc2 = Text("it is NOT a function!", font_size=32, color=RED)
        desc2.next_to(desc, DOWN, buff=0.5)
        self.play(Write(header), FadeIn(desc))
        self.play(FadeIn(desc2))
        self.wait(d[6] - 2.5)
        self.play(FadeOut(header), FadeOut(desc), FadeOut(desc2))

        # --- Segment 7: All functions are relations ---
        header = Text("The Relationship", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        line1 = Text("Every function IS a relation", font_size=32, color=GREEN)
        line2 = Text("But NOT every relation is a function", font_size=32, color=RED)
        line2.next_to(line1, DOWN, buff=0.5)
        big_c = Circle(radius=2.0, color=YELLOW, stroke_width=2).move_to(DOWN * 0.5)
        big_l = Text("Relations", font_size=24, color=YELLOW).next_to(big_c, UP, buff=-0.3)
        sm_c = Circle(radius=1.0, color=GREEN, stroke_width=2).move_to(DOWN * 0.5)
        sm_l = Text("Functions", font_size=24, color=GREEN).move_to(sm_c)
        self.play(Write(header))
        self.play(FadeIn(line1), FadeIn(line2))
        self.wait(d[7] - 2.5)
        self.play(FadeOut(header), FadeOut(line1), FadeOut(line2))

        # --- Segment 8: Domain, range, notation ---
        header = Text("Function Notation", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        items = VGroup(
            Text("Domain: set of all inputs", font_size=28, color=YELLOW),
            Text("Range: set of all outputs", font_size=28, color=GREEN),
            MathTex(r"f: A \to B", font_size=36, color=WHITE),
            MathTex(r"f(x) = y", font_size=36, color=WHITE),
        ).arrange(DOWN, buff=0.35)
        self.play(Write(header))
        self.play(LaggedStart(*[FadeIn(it) for it in items], lag_ratio=0.3))
        self.wait(d[8] - 2.5)
        self.play(FadeOut(header), FadeOut(items))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("A function is a relation where\neach input has exactly one output", font_size=36, color=GOLD)
        sub = Text("All functions are relations, not all relations are functions", font_size=26, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
