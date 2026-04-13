from manim import *


class HandshakingLemmaScene(Scene):
    D = [6.0, 5.688, 5.448, 5.904, 5.328, 5.088, 4.896, 4.848, 4.728, 4.66]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def construct(self):
        e = 0.0
        title = Text("Handshaking lemma", font_size=38, color=BLUE).to_edge(UP, buff=0.12)
        self.play(Write(title), run_time=0.55)
        e += 0.55
        self.wseg(0, e)

        e = 0.0
        form = MathTex("\\sum_{v}", "\\deg(v)", "=", "2|E|", font_size=40).shift(UP * 2.0)
        self.play(Write(form), run_time=0.6)
        e += 0.6
        self.wseg(1, e)

        e = 0.0
        pos = [UP * 0.6, LEFT * 1.8 + DOWN * 0.4, RIGHT * 1.8 + DOWN * 0.4, DOWN * 1.5]
        dots = VGroup(*[Dot(p, radius=0.13, color=YELLOW) for p in pos])
        edg = [(0, 1), (0, 2), (0, 3), (1, 2)]
        edges = VGroup(*[Line(pos[i], pos[j], color=GRAY_B, stroke_width=3) for i, j in edg])
        self.play(*[GrowFromCenter(d) for d in dots], run_time=0.55)
        self.play(*[Create(x) for x in edges], run_time=0.55)
        e += 1.1
        self.wseg(2, e)

        e = 0.0
        degs = ["3", "2", "2", "1"]
        dlabs = VGroup(
            *[
                Text("deg " + degs[i], font_size=22, color=TEAL).next_to(dots[i], UP if i == 0 else DOWN, buff=0.2)
                for i in range(4)
            ]
        )
        self.play(FadeIn(dlabs), run_time=0.55)
        e += 0.55
        self.wseg(3, e)

        e = 0.0
        self.play(Indicate(edges[0], scale_factor=1.03), run_time=0.5)
        self.play(Indicate(edges[1], scale_factor=1.03), run_time=0.5)
        e += 1.0
        self.wseg(4, e)

        e = 0.0
        self.play(Indicate(form[3], scale_factor=1.08), run_time=0.55)
        e += 0.55
        self.wseg(5, e)

        e = 0.0
        chk = MathTex("3+2+2+1", "=", "8", "=", "2\\times 4", font_size=32, color=GREEN).shift(DOWN * 2.05)
        self.play(Write(chk), run_time=0.55)
        e += 0.55
        self.wseg(6, e)

        e = 0.0
        self.play(Indicate(dots, scale_factor=1.1), run_time=0.5)
        e += 0.5
        self.wseg(7, e)

        e = 0.0
        self.play(Indicate(edges, scale_factor=1.02), run_time=0.5)
        e += 0.5
        self.wseg(8, e)

        e = 0.0
        fin = Text("Each edge contributes two to the degree sum", font_size=22, color=GOLD).next_to(chk, DOWN, buff=0.35)
        self.play(FadeIn(fin), run_time=0.5)
        e += 0.5
        self.wseg(9, e)
        self.wait(0.5)
