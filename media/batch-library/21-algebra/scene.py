from manim import *


class VertexFormScene(Scene):
    D = [6.672, 5.16, 7.536, 4.032, 4.896, 5.808, 4.944, 5.184]

    def construct(self):
        d = self.D
        S = {str(i): 0.65 for i in range(7)}

        vf = MathTex(r"y = a(x-h)^2 + k", font_size=44, color=GOLD).move_to(UP * 1.2)
        self.play(Write(vf), run_time=2.2)
        self.wait(d[0] - 2.2)
        self.play(FadeOut(vf), run_time=S["0"])

        axes = Axes(
            x_range=[-1, 5, 1],
            y_range=[-1, 5, 1],
            x_length=6.0,
            y_length=4.5,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.2)
        al = axes.get_axis_labels(x_label="x", y_label="y")
        parent = axes.plot(lambda x: 0.45 * x**2, x_range=[-0.2, 2.8], color=BLUE, stroke_width=3)
        vtx0 = Dot(axes.c2p(0, 0), color=YELLOW, radius=0.1)
        vlabel = MathTex(r"(h,k)", font_size=30, color=YELLOW).next_to(vtx0, DL, buff=0.15)
        self.play(Create(axes), Write(al), run_time=1.8)
        self.play(Create(parent), GrowFromCenter(vtx0), Write(vlabel), run_time=2.0)
        self.wait(d[1] - 3.8)
        self.play(FadeOut(vlabel), run_time=S["1"])

        shifted_h = axes.plot(lambda x: 0.45 * (x - 1.2) ** 2, x_range=[0.2, 4.2], color=GREEN, stroke_width=3)
        vtx1 = Dot(axes.c2p(1.2, 0), color=YELLOW, radius=0.1)
        htxt = Text("Replace x with (x − h) → shift h", font_size=24, color=GREEN).to_edge(UP, buff=0.35)
        self.play(FadeIn(htxt, shift=DOWN * 0.1), run_time=1.0)
        self.play(ReplacementTransform(parent, shifted_h), Transform(vtx0, vtx1), run_time=2.2)
        self.wait(d[2] - 3.2)
        self.play(FadeOut(htxt), run_time=S["2"])

        shifted_k = axes.plot(lambda x: 0.45 * (x - 1.2) ** 2 + 1.0, x_range=[0.2, 4.2], color=ORANGE, stroke_width=3)
        vtx2 = Dot(axes.c2p(1.2, 1.0), color=YELLOW, radius=0.1)
        ktxt = Text("+ k shifts up or down", font_size=26, color=ORANGE).to_edge(UP, buff=0.35)
        self.play(FadeIn(ktxt, shift=DOWN * 0.1), run_time=1.0)
        self.play(ReplacementTransform(shifted_h, shifted_k), Transform(vtx0, vtx2), run_time=1.5)
        self.wait(d[3] - 2.5)
        self.play(FadeOut(ktxt), run_time=S["3"])

        steep = axes.plot(lambda x: 0.75 * (x - 1.2) ** 2 + 1.0, x_range=[0.15, 4.0], color=RED, stroke_width=3)
        atxt = Text("|a| stretches; negative a flips", font_size=26, color=RED).to_edge(UP, buff=0.35)
        self.play(FadeIn(atxt, shift=DOWN * 0.1), run_time=0.9)
        self.play(ReplacementTransform(shifted_k, steep), run_time=1.5)
        self.wait(d[4] - 2.4)
        self.play(FadeOut(atxt), run_time=S["4"])

        eq = MathTex(r"y=a(x-h)^2+k", font_size=38, color=GOLD).to_edge(UP, buff=0.3)
        tip = Text("Vertex at (h,  k) — read it from the form", font_size=26, color=WHITE).next_to(eq, DOWN, buff=0.35)
        self.play(Write(eq), FadeIn(tip, shift=UP * 0.1), run_time=2.0)
        self.wait(d[5] - 2.0)
        self.play(FadeOut(tip), run_time=S["5"])

        demo = Text("h and k slide the parent y = x²", font_size=28, color=BLUE).to_edge(UP, buff=0.35)
        wide = axes.plot(lambda x: 0.35 * (x - 0.5) ** 2 + 0.3, x_range=[-0.2, 4.5], color=PURPLE, stroke_width=3)
        vtx3 = Dot(axes.c2p(0.5, 0.3), color=YELLOW, radius=0.1)
        self.play(FadeIn(demo, shift=DOWN * 0.1), run_time=1.0)
        self.play(ReplacementTransform(steep, wide), Transform(vtx0, vtx3), run_time=2.0)
        self.wait(d[6] - 3.0)
        self.play(FadeOut(demo), run_time=S["6"])

        fin = Text("Vertex form: shifts + stretch in one expression", font_size=28, color=GOLD, line_spacing=1.05).move_to(UP * 0.9)
        self.play(Write(fin), run_time=1.8)
        self.wait(d[7] - 1.8 - 1.0)
        self.play(
            FadeOut(fin),
            FadeOut(eq),
            FadeOut(wide),
            FadeOut(vtx0),
            FadeOut(axes),
            FadeOut(al),
            run_time=1.0,
        )
