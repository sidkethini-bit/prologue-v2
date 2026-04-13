from manim import *


class FloorCeilingScene(Scene):
    D = [7.48, 4.85, 5.53, 6.58, 6.43, 4.4, 5.23, 5.23, 7.33, 6.43]

    def construct(self):
        d = self.D
        t0 = Text("Floor and ceiling: snap to nearby integers", font_size=32)
        self.play(Write(t0), run_time=0.5)
        self.wait(d[0] - 0.5)

        self.play(FadeOut(t0), run_time=0.5)
        nl = NumberLine(
            x_range=[0, 4, 1],
            length=10,
            include_numbers=True,
            font_size=28,
        ).shift(DOWN * 0.3)
        self.play(Create(nl), run_time=0.5)
        self.wait(d[1] - 0.5)

        pt = nl.n2p(2.7)
        dot = Dot(pt, color=YELLOW, radius=0.12)
        lbl = MathTex("2.7", font_size=36).next_to(dot, UP, buff=0.2)
        self.play(FadeIn(dot), Write(lbl), run_time=0.5)
        self.wait(d[2] - 0.5)

        floor_tex = MathTex(r"\lfloor 2.7 \rfloor = 2", font_size=36, color=BLUE)
        floor_tex.to_edge(UP)
        snap_down = Arrow(pt, nl.n2p(2), color=BLUE, buff=0.08)
        self.play(Write(floor_tex), GrowFromCenter(snap_down), run_time=0.5)
        self.wait(d[3] - 0.5)

        ceil_tex = MathTex(r"\lceil 2.7 \rceil = 3", font_size=36, color=GREEN)
        ceil_tex.next_to(floor_tex, DOWN, buff=0.25)
        snap_up = Arrow(pt, nl.n2p(3), color=GREEN, buff=0.08)
        self.play(Write(ceil_tex), GrowFromCenter(snap_up), run_time=0.5)
        self.wait(d[4] - 0.5)

        self.play(
            FadeOut(floor_tex), FadeOut(ceil_tex), FadeOut(snap_down), FadeOut(snap_up),
            run_time=0.5,
        )
        ex = Text("Example: 2.7 between 2 and 3", font_size=30)
        ex.to_edge(UP)
        self.play(Write(ex), run_time=0.5)
        self.wait(d[5] - 0.5)

        fl = MathTex(r"\text{floor}(2.7) = 2", font_size=38, color=BLUE)
        fl.next_to(ex, DOWN, buff=0.35)
        d2 = Dot(nl.n2p(2), color=BLUE, radius=0.1)
        self.play(Write(fl), FadeIn(d2), run_time=0.5)
        self.wait(d[6] - 0.5)

        cl = MathTex(r"\text{ceil}(2.7) = 3", font_size=38, color=GREEN)
        cl.next_to(fl, DOWN, buff=0.3)
        d3 = Dot(nl.n2p(3), color=GREEN, radius=0.1)
        self.play(Write(cl), FadeIn(d3), run_time=0.5)
        self.wait(d[7] - 0.5)

        self.play(FadeOut(ex), FadeOut(fl), FadeOut(cl), run_time=0.5)
        rule = Text("Floor rounds down; ceiling rounds up", font_size=30)
        rule.to_edge(UP)
        self.play(Write(rule), Indicate(dot, scale_factor=1.2), run_time=0.5)
        self.wait(d[8] - 0.5)

        self.play(FadeOut(rule), run_time=0.5)
        sumr = VGroup(
            Text("Floor: neighbor below", font_size=28, color=BLUE),
            Text("Ceiling: neighbor above", font_size=28, color=GREEN),
        ).arrange(DOWN, buff=0.35).to_edge(UP)
        self.play(Write(sumr), run_time=0.5)
        self.wait(d[9] - 0.5)

        self.play(
            FadeOut(sumr), FadeOut(dot), FadeOut(lbl), FadeOut(d2), FadeOut(d3), FadeOut(nl),
            run_time=0.5,
        )
        self.wait(0.5)
