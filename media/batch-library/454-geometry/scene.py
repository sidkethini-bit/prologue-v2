from manim import *


class GenScene454(Scene):
    def construct(self):
        D = [7.1, 5.13, 4.92, 5.18, 6.12, 5.01, 9.91, 8.2] * 8
        i = 0
        title = Text("Circle Area as a Limit of Polygons", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.55
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        R = 1.55
        O = DOWN * 0.2
        circ = Circle(radius=R, color=BLUE, stroke_width=3).move_to(O)
        cap = Text("Start with a circle of radius r", font_size=22).to_edge(DOWN, buff=0.32)
        main = VGroup(circ, cap)
        rt = 1.0
        self.play(Create(circ), FadeIn(cap), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        def poly(n, col=YELLOW):
            return RegularPolygon(n, radius=R, color=col, stroke_width=3).move_to(O)

        p4 = poly(4, GREEN)
        cap2 = Text("Inscribe a square (n = 4) — corners touch the rim", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.35
        self.play(FadeOut(cap), run_time=rt)
        r0 = rt
        rt = 1.0
        self.play(Create(p4), FadeIn(cap2), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        p5 = poly(5, ORANGE)
        cap3 = Text("Add sides: regular pentagon (n = 5)", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.35
        self.play(FadeOut(VGroup(p4, cap2)), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(Create(p5), FadeIn(cap3), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        p6 = poly(6, PURPLE)
        cap4 = Text("Hexagon (n = 6) hugs the circle tighter", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.35
        self.play(FadeOut(VGroup(p5, cap3)), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(Create(p6), FadeIn(cap4), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        p8 = poly(8, GOLD)
        cap5 = Text("Octagon (n = 8) nearly fills the disk", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.35
        self.play(FadeOut(VGroup(p6, cap4)), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(Create(p8), FadeIn(cap5), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        f1 = MathTex(r"A_n=\tfrac{1}{2} n r^2 \sin\!\left(\tfrac{2\pi}{n}\right)", font_size=24).shift(UP * 1.35)
        lim = MathTex(r"n\to\infty \Rightarrow A_n \to \pi r^2", font_size=24).next_to(f1, DOWN, buff=0.22)
        cap67 = Text("Polygon area formula; as n grows, A_n converges to πr²", font_size=22).to_edge(DOWN, buff=0.28)
        rt = 0.35
        self.play(FadeOut(cap5), run_time=rt)
        r0 = rt
        rt = 1.25
        self.play(Write(f1), Write(lim), FadeIn(cap67), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, circ, p8, f1, lim, cap67)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "Inscribed regular n-gons have area A_n = ½·n·r²·sin(2π/n), which approaches πr²\nas n grows—this is the polygonal limit definition of circle area.",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.05
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
