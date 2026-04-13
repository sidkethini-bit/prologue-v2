from manim import *


class BayesTheoremScene(Scene):
    D = [7.4, 6.65, 6.28, 6.65, 6.42, 7.03, 8.3, 6.8, 6.88, 9.72]

    def construct(self):
        d = self.D
        root = np.array([0, 2.2, 0])
        h = np.array([-2.2, 0.2, 0])
        nh = np.array([2.2, 0.2, 0])
        he = np.array([-2.9, -1.8, 0])
        nhe = np.array([-1.5, -1.8, 0])
        nhe2 = np.array([1.5, -1.8, 0])
        nhe3 = np.array([2.9, -1.8, 0])

        t0 = Text("Bayes: update prior with evidence", font_size=38, color=GOLD).to_edge(UP, buff=0.28)
        self.play(Write(t0), run_time=0.9)
        self.wait(max(0.0, d[0] - 0.9))

        l0 = Text("Start", font_size=26, color=WHITE).move_to(root + UP * 0.35)
        self.play(FadeIn(l0), run_time=0.55)
        self.wait(max(0.0, d[1] - 0.55))

        e1 = Line(root, h, color=BLUE)
        e2 = Line(root, nh, color=BLUE)
        th = MathTex(r"H", font_size=32, color=BLUE).next_to(h, LEFT, buff=0.15)
        tnh = MathTex(r"H^{c}", font_size=32, color=TEAL).next_to(nh, RIGHT, buff=0.15)
        self.play(Create(e1), Create(e2), FadeIn(th), FadeIn(tnh), run_time=1.0)
        self.wait(max(0.0, d[2] - 1.0))

        e3 = Line(h, he, color=YELLOW)
        e4 = Line(h, nhe, color=GRAY)
        e5 = Line(nh, nhe2, color=YELLOW)
        e6 = Line(nh, nhe3, color=GRAY)
        te = MathTex(r"E", font_size=28, color=YELLOW).next_to(he, DOWN, buff=0.12)
        self.play(Create(e3), Create(e4), Create(e5), Create(e6), FadeIn(te), run_time=1.05)
        self.wait(max(0.0, d[3] - 1.05))

        mul = Text("Path weight = prior × likelihood along branches", font_size=24, color=WHITE).to_edge(DOWN, buff=0.26)
        self.play(FadeIn(mul), run_time=0.8)
        self.wait(max(0.0, d[4] - 0.8))
        self.play(FadeOut(mul), run_time=0.5)

        tot = MathTex(r"P(E)=\sum P(H_i)P(E\mid H_i)", font_size=30, color=GREEN).to_edge(DOWN, buff=0.32)
        self.play(Write(tot), run_time=0.95)
        self.wait(max(0.0, d[5] - 0.95))
        self.play(FadeOut(tot), run_time=0.5)

        post = MathTex(r"P(H\mid E)=\frac{P(H)P(E\mid H)}{P(E)}", font_size=30, color=MAROON_B).to_edge(DOWN, buff=0.3)
        self.play(Write(post), run_time=1.0)
        self.wait(max(0.0, d[6] - 1.0))
        self.play(FadeOut(post), run_time=0.5)

        tree = Text("Tree = same arithmetic, easier bookkeeping", font_size=26, color=TEAL).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(tree), run_time=0.72)
        self.wait(max(0.0, d[7] - 0.72))
        self.play(FadeOut(tree), run_time=0.5)

        lik = Text("Stronger evidence under H shifts posterior toward H", font_size=22, color=ORANGE).to_edge(DOWN, buff=0.24)
        self.play(FadeIn(lik), run_time=0.78)
        self.wait(max(0.0, d[8] - 0.78))
        self.play(FadeOut(lik), run_time=0.5)

        fin = Text("Rare evidence under both? Posterior stays near the prior", font_size=22, color=YELLOW).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(fin), run_time=0.85)
        self.wait(max(0.0, d[9] - 0.85))

        grp = VGroup(l0, e1, e2, e3, e4, e5, e6, th, tnh, te)
        self.play(FadeOut(t0), FadeOut(grp), FadeOut(fin), run_time=0.5)
        self.wait(0.5)
