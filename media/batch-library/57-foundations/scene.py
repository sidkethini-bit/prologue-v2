from manim import *

class SetBuilderIntervalScene(Scene):
    D = [7.51, 9.48, 10.8, 9.24, 9.4, 8.88, 10.29, 10.27, 8.83, 9.28]

    def construct(self):
        d = self.D

        # --- Segment 0: Title ---
        title = Text("Set-Builder & Interval Notation", font_size=42, color=BLUE)
        subtitle = Text("Two Ways to Describe Sets", font_size=28, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(d[0] - 2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # --- Segment 1: Set-builder notation ---
        header = Text("Set-Builder Notation", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        notation = MathTex(r"\{x \mid 1 < x \leq 4\}", font_size=48, color=YELLOW)
        desc = Text("Read: the set of all x such that\n1 is less than x and x is at most 4", font_size=28, color=WHITE)
        desc.next_to(notation, DOWN, buff=0.6)
        self.play(Write(header), Write(notation))
        self.play(FadeIn(desc))
        self.wait(d[1] - 3)
        self.play(FadeOut(header), FadeOut(notation), FadeOut(desc))

        # --- Segment 2: Interval notation ---
        header = Text("Interval Notation", font_size=40, color=BLUE).to_edge(UP, buff=0.5)
        interval = MathTex(r"(1,\; 4]", font_size=52, color=GREEN)
        desc = Text("Parenthesis = excluded,  Bracket = included", font_size=28, color=WHITE)
        desc.next_to(interval, DOWN, buff=0.6)
        self.play(Write(header), Write(interval))
        self.play(FadeIn(desc))
        self.wait(d[2] - 3)
        self.play(FadeOut(header), FadeOut(interval), FadeOut(desc))

        # --- Segment 3: Side-by-side comparison ---
        header = Text("Same Set, Two Notations", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        sb = MathTex(r"\{x \mid 1 < x \leq 4\}", font_size=40, color=YELLOW).move_to(LEFT * 2.5)
        eq = MathTex(r"=", font_size=44, color=WHITE)
        iv = MathTex(r"(1,\; 4]", font_size=44, color=GREEN).move_to(RIGHT * 2.5)
        self.play(Write(header))
        self.play(Write(sb), Write(eq), Write(iv))
        self.wait(d[3] - 2.5)
        self.play(FadeOut(header), FadeOut(sb), FadeOut(eq), FadeOut(iv))

        # --- Segment 4: Number line with dots ---
        header = Text("On a Number Line", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        nl = NumberLine(x_range=[-1, 6, 1], length=10, include_numbers=True, font_size=28)
        nl.shift(DOWN * 0.5)
        open_dot = Circle(radius=0.12, color=RED, stroke_width=3).move_to(nl.n2p(1))
        closed_dot = Dot(nl.n2p(4), radius=0.12, color=GREEN)
        ol = Text("open", font_size=24, color=RED).next_to(open_dot, DOWN, buff=0.3)
        cl = Text("closed", font_size=24, color=GREEN).next_to(closed_dot, DOWN, buff=0.3)
        self.play(Write(header), Create(nl))
        self.play(Create(open_dot), FadeIn(ol))
        self.play(Create(closed_dot), FadeIn(cl))
        self.wait(d[4] - 3.5)
        self.play(FadeOut(ol), FadeOut(cl))

        # --- Segment 5: Highlight the region ---
        region = Line(nl.n2p(1), nl.n2p(4), stroke_width=8, color=YELLOW)
        label = Text("All values in this region", font_size=28, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(Create(region), Write(label))
        self.wait(d[5] - 2)
        self.play(FadeOut(header), FadeOut(nl), FadeOut(open_dot), FadeOut(closed_dot), FadeOut(region), FadeOut(label))

        # --- Segment 6: Open vs closed ---
        header = Text("Open vs Closed Endpoints", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        r1 = VGroup(
            MathTex(r"(", font_size=52, color=RED),
            Text("  or  ", font_size=28, color=WHITE),
            MathTex(r")", font_size=52, color=RED),
            Text("  =  NOT included", font_size=30, color=RED),
        ).arrange(RIGHT, buff=0.2).move_to(UP * 0.5)
        r2 = VGroup(
            MathTex(r"[", font_size=52, color=GREEN),
            Text("  or  ", font_size=28, color=WHITE),
            MathTex(r"]", font_size=52, color=GREEN),
            Text("  =  IS included", font_size=30, color=GREEN),
        ).arrange(RIGHT, buff=0.2).move_to(DOWN * 0.8)
        self.play(Write(header))
        self.play(FadeIn(r1))
        self.play(FadeIn(r2))
        self.wait(d[6] - 3)
        self.play(FadeOut(header), FadeOut(r1), FadeOut(r2))

        # --- Segment 7: Second example ---
        header = Text("Another Example", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        sb2 = MathTex(r"\{x \mid -2 \leq x < 5\}", font_size=40, color=YELLOW)
        iv2 = MathTex(r"[-2,\; 5)", font_size=44, color=GREEN)
        iv2.next_to(sb2, DOWN, buff=0.5)
        desc = Text("Closed at -2, open at 5", font_size=28, color=WHITE)
        desc.next_to(iv2, DOWN, buff=0.5)
        self.play(Write(header), Write(sb2))
        self.play(Write(iv2))
        self.play(FadeIn(desc))
        self.wait(d[7] - 3.5)
        self.play(FadeOut(header), FadeOut(sb2), FadeOut(iv2), FadeOut(desc))

        # --- Segment 8: Summary ---
        header = Text("Quick Reference", font_size=38, color=BLUE).to_edge(UP, buff=0.5)
        items = VGroup(
            MathTex(r"(a, b) \;\longleftrightarrow\; a < x < b", font_size=34),
            MathTex(r"[a, b] \;\longleftrightarrow\; a \leq x \leq b", font_size=34),
            MathTex(r"(a, b] \;\longleftrightarrow\; a < x \leq b", font_size=34),
            MathTex(r"[a, b) \;\longleftrightarrow\; a \leq x < b", font_size=34),
        ).arrange(DOWN, buff=0.4)
        self.play(Write(header))
        self.play(LaggedStart(*[FadeIn(it) for it in items], lag_ratio=0.3))
        self.wait(d[8] - 3)
        self.play(FadeOut(header), FadeOut(items))

        # --- Segment 9: Takeaway ---
        star = Text("★", font_size=48, color=GOLD).to_edge(UP, buff=0.8)
        msg = Text("Set-builder and interval notation\ndescribe the same sets differently", font_size=36, color=GOLD)
        sub = Text("( ) = open endpoint    [ ] = closed endpoint", font_size=28, color=WHITE)
        sub.next_to(msg, DOWN, buff=0.5)
        self.play(FadeIn(star), Write(msg))
        self.play(FadeIn(sub))
        self.wait(d[9] - 2.5)
        self.play(FadeOut(star), FadeOut(msg), FadeOut(sub))
