from manim import *


class GenScene413(Scene):
    def construct(self):
        D = [7.39, 5.66, 5.4, 5.47, 6.98, 6.64, 5.61, 6.96] * 8
        i = 0
        title = Text("Segments, Rays, and Lines", font_size=28, color=GOLD).to_edge(UP)
        rt = 0.55
        self.play(Write(title), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        a, b = LEFT * 2.5 + DOWN * 0.4, RIGHT * 2.0 + DOWN * 0.4
        seg = Line(a, b, color=BLUE, stroke_width=5)
        da, db = Dot(a, color=YELLOW), Dot(b, color=YELLOW)
        ls = Text("Segment AB: two endpoints, finite length; dots mark both ends", font_size=22).to_edge(DOWN, buff=0.3)
        main = VGroup(seg, da, db, ls)
        rt = 1.1
        self.play(Create(seg), FadeIn(da), FadeIn(db), FadeIn(ls), run_time=rt)
        self.wait(D[i] - rt)
        i += 1
        ray = Arrow(LEFT * 2.2 + UP * 0.9, RIGHT * 2.8 + UP * 0.9, buff=0, color=GREEN, stroke_width=5)
        dr = Dot(ray.get_start(), color=YELLOW)
        lr = Text("Ray: one endpoint, infinite direction shown by an arrow", font_size=22).to_edge(DOWN, buff=0.3)
        rt = 0.35
        self.play(FadeOut(VGroup(seg, da, db, ls)), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(FadeIn(dr), GrowArrow(ray), FadeIn(lr), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        ln = DoubleArrow(LEFT * 3.0 + UP * 1.9, RIGHT * 3.0 + UP * 1.9, buff=0, color=ORANGE, stroke_width=5)
        ll = Text("Line: arrows on both ends—extends forever in each direction", font_size=22).to_edge(DOWN, buff=0.28)
        rt = 0.35
        self.play(FadeOut(VGroup(dr, ray, lr)), run_time=rt)
        r0 = rt
        rt = 1.05
        self.play(GrowArrow(ln), FadeIn(ll), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        cmp = Text(
            "Segment bounded; ray half-infinite; line bi-infinite—use dots and arrows to read the type",
            font_size=22,
        ).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(VGroup(ln, ll)), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(cmp), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        fin = Text("Notation: segment AB, ray from A through B, line AB with arrows both ways", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(cmp), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(fin), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        recap = Text("Two dots ⇒ segment; one dot + arrow ⇒ ray; double arrow ⇒ line", font_size=22).shift(UP * 0.05)
        rt = 0.35
        self.play(FadeOut(fin), run_time=rt)
        r0 = rt
        rt = 0.95
        self.play(FadeIn(recap), run_time=rt)
        self.wait(D[i] - r0 - rt)
        i += 1
        rt = 0.35
        self.play(FadeOut(VGroup(title, recap)), run_time=rt)
        r0 = rt
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        body = Text(
            "Segments have two endpoints; rays have one endpoint and an arrow;\nlines show arrows on both sides to mean infinite extension.",
            font_size=22,
        ).next_to(kt, DOWN, buff=0.28)
        rt = 1.05
        self.play(Write(kt), FadeIn(body), run_time=rt)
        self.wait(D[i] - r0 - rt)
        self.wait(5)
