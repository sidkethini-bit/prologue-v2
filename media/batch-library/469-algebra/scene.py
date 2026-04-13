from manim import *


class InverseProcessScene(Scene):
    D = [6.626, 6.554, 7.922, 7.178, 7.178, 6.578, 7.298, 7.874, 7.610, 6.722]

    def construct(self):
        d = self.D
        title = Text("Inverse = reverse the steps", font_size=40, color=BLUE)
        self.play(Write(title), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(title.animate.scale(0.48).to_edge(UP), run_time=0.55)
        fdef = MathTex(r"f:\ \text{add }3,\ \text{then }\times 2", font_size=38, color=YELLOW).shift(UP * 1.2)
        self.play(Write(fdef), run_time=1.0)
        self.wait(d[1] - 0.55 - 1.0)

        box = Rectangle(width=5.5, height=1.2, color=WHITE).shift(LEFT * 0.2 + DOWN * 0.1)
        a1 = Arrow(LEFT * 2.5 + DOWN * 0.1, LEFT * 1.2 + DOWN * 0.1, buff=0, color=GREEN)
        t1 = Text("+3", font_size=32, color=GREEN).next_to(a1, UP, buff=0.08)
        a2 = Arrow(RIGHT * 0.2 + DOWN * 0.1, RIGHT * 1.5 + DOWN * 0.1, buff=0, color=GREEN)
        t2 = Text("×2", font_size=32, color=GREEN).next_to(a2, UP, buff=0.08)
        forward = VGroup(box, a1, t1, a2, t2)
        note = Text("Undo ×2 first: divide by 2", font_size=28, color=ORANGE).to_edge(DOWN)
        self.play(Create(box), GrowFromCenter(a1), FadeIn(t1), GrowFromCenter(a2), FadeIn(t2), FadeIn(note), run_time=1.2)
        self.wait(d[2] - 1.2)

        self.play(FadeOut(note), run_time=0.5)
        note2 = Text("Then undo +3: subtract 3", font_size=28, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(note2), run_time=0.65)
        self.wait(d[3] - 0.5 - 0.65)

        self.play(FadeOut(note2), run_time=0.5)
        inv = MathTex(r"f^{-1}:\ \div 2,\ \text{then }-3", font_size=38, color=PURPLE).shift(DOWN * 1.85)
        self.play(Write(inv), run_time=1.0)
        self.wait(d[4] - 0.5 - 1.0)

        self.play(FadeOut(forward), FadeOut(inv), run_time=0.5)
        chk1 = MathTex(r"f(4)=((4+3)\times2)=14", font_size=36, color=WHITE).shift(UP * 0.5)
        self.play(Write(chk1), run_time=1.0)
        self.wait(d[5] - 0.5 - 1.0)

        self.play(FadeOut(chk1), run_time=0.5)
        chk2 = MathTex(r"f^{-1}(14)=(14\div2)-3=4", font_size=36, color=GREEN).shift(UP * 0.5)
        self.play(Write(chk2), run_time=1.05)
        self.wait(d[6] - 0.5 - 1.05)

        self.play(FadeOut(chk2), run_time=0.5)
        diag = DashedLine(LEFT * 2.5 + DOWN * 1.2, RIGHT * 2.5 + UP * 1.0, color=GRAY)
        refl = Text("Inverses swap roles; graphs reflect across y = x", font_size=26, color=GOLD).to_edge(DOWN)
        self.play(Create(diag), FadeIn(refl), run_time=1.0)
        self.wait(d[7] - 0.5 - 1.0)

        self.play(FadeOut(diag), FadeOut(refl), run_time=0.5)
        dom = Text("Sometimes we restrict the domain so the inverse is well-defined", font_size=26, color=TEAL).to_edge(DOWN)
        self.play(FadeIn(dom), run_time=0.85)
        self.wait(d[8] - 0.5 - 0.85)

        self.play(FadeOut(dom), run_time=0.5)
        mantra = Text("Reverse order: last operation undone first", font_size=32, color=ORANGE).to_edge(DOWN)
        self.play(FadeIn(mantra), run_time=0.75)
        self.wait(d[9] - 0.5 - 0.75)

        self.play(FadeOut(mantra), FadeOut(fdef), FadeOut(title), run_time=0.5)
        self.wait(0.5)
