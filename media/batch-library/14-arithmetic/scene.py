from manim import *

class PercentChangeScene(Scene):
    D = [8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 8.0]

    def construct(self):
        d = self.D

        # Seg 0: Title
        title = Text("Percent Increase & Decrease", font_size=42, color=BLUE)
        sub = Text("How bars grow and shrink", font_size=26, color=GRAY).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=0.8)
        self.play(FadeIn(sub), run_time=0.5)
        self.wait(d[0] - 1.3)

        # Seg 1: Show $100 bar
        self.play(FadeOut(title), FadeOut(sub), run_time=0.5)
        bar = Rectangle(width=2, height=3, color=GREEN, fill_opacity=0.5, stroke_width=3).move_to(LEFT * 1.5 + DOWN * 0.3)
        lbl = MathTex(r"\$100", font_size=36).next_to(bar, DOWN, buff=0.2)
        head = Text("Starting value", font_size=26).to_edge(UP, buff=0.5)
        self.play(Create(bar), Write(lbl), FadeIn(head), run_time=1.0)
        self.wait(d[1] - 1.5)

        # Seg 2: +20% increase
        self.play(FadeOut(head), run_time=0.3)
        pct = Text("+20%", font_size=36, color=GREEN).to_edge(UP, buff=0.5)
        calc = MathTex(r"20\% \times 100 = 20", font_size=30, color=GREEN).next_to(pct, DOWN, buff=0.2)
        self.play(FadeIn(pct), Write(calc), run_time=0.8)
        grow = Rectangle(width=2, height=0.6, color=GREEN, fill_opacity=0.3, stroke_width=3)
        grow.next_to(bar, UP, buff=0)
        self.play(FadeIn(grow), run_time=0.6)
        new_lbl = MathTex(r"\$120", font_size=36, color=GREEN).next_to(VGroup(bar, grow), DOWN, buff=0.2)
        self.play(Transform(lbl, new_lbl), run_time=0.5)
        self.wait(d[2] - 2.2)

        # Seg 3: Explain growth
        explain = Text("Added 20% of the original $100", font_size=26).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(explain), run_time=0.5)
        self.wait(d[3] - 0.5)

        # Seg 4: Now show -20% setup
        self.play(FadeOut(explain), FadeOut(pct), FadeOut(calc), run_time=0.4)
        bar2 = Rectangle(width=2, height=3.6, color=GREEN, fill_opacity=0.5, stroke_width=3).move_to(RIGHT * 2 + DOWN * 0.0)
        lbl2 = MathTex(r"\$120", font_size=36).next_to(bar2, DOWN, buff=0.2)
        pct2 = Text("-20%", font_size=36, color=RED).to_edge(UP, buff=0.5)
        calc2 = MathTex(r"20\% \times 120 = 24", font_size=30, color=RED).next_to(pct2, DOWN, buff=0.2)
        self.play(Create(bar2), Write(lbl2), FadeIn(pct2), Write(calc2), run_time=1.0)
        self.wait(d[4] - 1.4)

        # Seg 5: Show shrink
        shrink = Rectangle(width=2, height=0.72, color=RED, fill_opacity=0.4, stroke_width=3)
        shrink.align_to(bar2, UP)
        cross = Line(shrink.get_left(), shrink.get_right(), color=RED, stroke_width=3)
        self.play(FadeIn(shrink), Create(cross), run_time=0.6)
        new_lbl2 = MathTex(r"\$96", font_size=36, color=RED).next_to(bar2, DOWN, buff=0.2)
        self.play(Transform(lbl2, new_lbl2), run_time=0.5)
        neq = MathTex(r"\$96 \neq \$100", font_size=40, color=RED).to_edge(DOWN, buff=0.5)
        self.play(Write(neq), run_time=0.6)
        self.wait(d[5] - 1.7)

        # Seg 6: Why not equal
        self.play(FadeOut(neq), FadeOut(pct2), FadeOut(calc2), run_time=0.4)
        why = Text("The base changed!", font_size=32, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(why), run_time=0.5)
        self.wait(d[6] - 0.9)

        # Seg 7: Explain bases
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        e1 = MathTex(r"+20\% \text{ was on } \$100", font_size=34, color=GREEN).move_to(UP * 1)
        e2 = MathTex(r"-20\% \text{ was on } \$120", font_size=34, color=RED).move_to(ORIGIN)
        note = Text("Different base → different result", font_size=28, color=YELLOW).move_to(DOWN * 1.2)
        self.play(Write(e1), run_time=0.5)
        self.play(Write(e2), run_time=0.5)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(d[7] - 1.5)

        # Seg 8: Formula
        self.play(FadeOut(e1), FadeOut(e2), FadeOut(note), run_time=0.4)
        f1 = MathTex(r"\text{New} = \text{Old} \times (1 + r)", font_size=38, color=GREEN).move_to(UP * 0.8)
        f2 = MathTex(r"\text{New} = \text{Old} \times (1 - r)", font_size=38, color=RED).move_to(DOWN * 0.5)
        self.play(Write(f1), run_time=0.7)
        self.play(Write(f2), run_time=0.7)
        self.wait(d[8] - 1.8)

        # Seg 9: Takeaway
        self.play(FadeOut(f1), FadeOut(f2), run_time=0.4)
        key = Text("Key Takeaway", font_size=36, color=GOLD).move_to(UP * 0.8)
        tip = Text("Always ask: percent of what?", font_size=32, color=WHITE).move_to(DOWN * 0.2)
        self.play(Write(key), run_time=0.5)
        self.play(FadeIn(tip), run_time=0.5)
        self.wait(d[9] - 1.4 - 0.5)
        self.play(FadeOut(key), FadeOut(tip), run_time=0.5)
