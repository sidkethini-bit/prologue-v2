from manim import *


class BinaryTreeTraversalScene(Scene):
    D = [5.064, 5.688, 5.496, 6.6, 5.376, 5.496, 5.568, 6.072, 6.768, 5.164]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Binary tree traversals", font_size=36, color=BLUE).to_edge(UP, buff=0.18)
        self.play(Write(title), run_time=0.5)
        e += 0.5
        self.wseg(0, e)

        e = 0.0
        # positions: small perfect tree depth 2
        r = UP * 0.9
        l1 = LEFT * 1.4 + DOWN * 0.5
        r1 = RIGHT * 1.4 + DOWN * 0.5
        l2 = LEFT * 2.1 + DOWN * 1.7
        r2 = LEFT * 0.7 + DOWN * 1.7
        l3 = RIGHT * 0.7 + DOWN * 1.7
        r3 = RIGHT * 2.1 + DOWN * 1.7
        pos = [r, l1, r1, l2, r2, l3, r3]
        labs = ["R", "A", "B", "1", "2", "3", "4"]
        nodes = VGroup(
            *[
                VGroup(Dot(p, radius=0.11, color=YELLOW), Text(labs[i], font_size=22).next_to(p, UP, buff=0.08))
                for i, p in enumerate(pos)
            ]
        )
        edges = VGroup(
            Line(r, l1, color=GRAY_B, stroke_width=3),
            Line(r, r1, color=GRAY_B, stroke_width=3),
            Line(l1, l2, color=GRAY_B, stroke_width=3),
            Line(l1, r2, color=GRAY_B, stroke_width=3),
            Line(r1, l3, color=GRAY_B, stroke_width=3),
            Line(r1, r3, color=GRAY_B, stroke_width=3),
        )
        self.play(*[GrowFromCenter(nodes[i][0]) for i in range(len(nodes))], run_time=0.55)
        self.play(*[Create(ed) for ed in edges], run_time=0.55)
        self.play(FadeIn(VGroup(*[nodes[i][1] for i in range(len(nodes))])), run_time=0.5)
        e += 1.6
        self.wseg(1, e)

        e = 0.0
        note = Text("Traversals visit every node once in a fixed order", font_size=24, color=TEAL).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(note), run_time=0.55)
        e += 0.55
        self.wseg(2, e)

        e = 0.0
        t1 = Text("In-order: left, node, right", font_size=26, color=WHITE).move_to(note)
        self.play(ReplacementTransform(note, t1), run_time=0.55)
        order_in = [3, 1, 4, 0, 5, 2, 6]
        for idx in order_in:
            self.play(Indicate(nodes[idx][0], color=GREEN, scale_factor=1.35), run_time=0.55)
        e += 0.55 + 3.85
        self.wseg(3, e)

        e = 0.0
        t2 = Text("Pre-order: node first", font_size=26, color=YELLOW).move_to(t1)
        self.play(ReplacementTransform(t1, t2), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        order_pre = [0, 1, 3, 4, 2, 5, 6]
        for idx in order_pre:
            self.play(Indicate(nodes[idx][0], color=YELLOW, scale_factor=1.35), run_time=0.5)
        e += 3.5
        self.wseg(5, e)

        e = 0.0
        t3 = Text("Post-order: node last", font_size=26, color=ORANGE).move_to(t2)
        self.play(ReplacementTransform(t2, t3), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        order_post = [3, 4, 1, 5, 6, 2, 0]
        for idx in order_post:
            self.play(Indicate(nodes[idx][0], color=ORANGE, scale_factor=1.35), run_time=0.55)
        e += 3.85
        self.wseg(7, e)

        e = 0.0
        t4 = Text("Order matters for printing and evaluation", font_size=24, color=WHITE).move_to(t3)
        self.play(ReplacementTransform(t3, t4), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        self.play(Indicate(VGroup(*[n[0] for n in nodes]), scale_factor=1.08), run_time=0.55)
        self.play(Rotate(VGroup(*[n[0] for n in nodes]), angle=0.08, run_time=0.55))
        e += 1.1
        self.wseg(9, e)
        self.wait(0.5)
