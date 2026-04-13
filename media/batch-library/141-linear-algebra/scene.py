from manim import *


class Diagonalize141Scene(Scene):
    D = [7.08, 6.41, 6.48, 5.95, 6.22, 6.48, 7.01, 6.77, 7.13, 6.12]

    def construct(self):
        d = self.D
        u = 0.0
        title = Text("Diagonalization: eigenbasis splits the map", font_size=32, weight=BOLD).to_edge(UP)
        self.play(Write(title), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[0] - u))
        u = 0.0

        e1 = MathTex(r"A=PDP^{-1}", font_size=40).shift(UP * 1.2)
        self.play(Write(e1), run_time=0.6)
        u += 0.6
        self.wait(max(0.0, d[1] - u))
        u = 0.0

        Pm = MathTex(r"P=[\mathbf{v}_1\ \mathbf{v}_2]", font_size=32).shift(UP * 0.15)
        Dm = MathTex(r"D=\begin{bmatrix}\lambda_1&0\\0&\lambda_2\end{bmatrix}", font_size=32).shift(DOWN * 0.95)
        self.play(Write(Pm), run_time=0.55)
        u += 0.55
        self.play(Write(Dm), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[2] - u))
        u = 0.0

        ch = MathTex(r"P^{-1}\mathbf{x}", font_size=34, color=BLUE).shift(DOWN * 2.15)
        self.play(FadeIn(ch), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[3] - u))
        u = 0.0

        self.play(FadeOut(ch), run_time=0.5)
        u += 0.5
        sc = MathTex(r"D\ \text{scales each eigen-coordinate separately}", font_size=28).shift(DOWN * 2.15)
        self.play(Write(sc), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[4] - u))
        u = 0.0

        self.play(FadeOut(sc), run_time=0.5)
        u += 0.5
        bk = MathTex(r"P\ \text{returns to the original basis}", font_size=30).shift(DOWN * 2.15)
        self.play(FadeIn(bk), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[5] - u))
        u = 0.0

        self.play(FadeOut(bk), run_time=0.5)
        u += 0.5
        pw = MathTex(r"A^k=PD^kP^{-1}", font_size=36, color=YELLOW).shift(DOWN * 2.15)
        self.play(Write(pw), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[6] - u))
        u = 0.0

        self.play(FadeOut(pw), run_time=0.5)
        u += 0.5
        sim = Text("Diagonal middle avoids dense cross coupling between coordinates", font_size=22).shift(DOWN * 2.35)
        self.play(FadeIn(sim), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[7] - u))
        u = 0.0

        self.play(FadeOut(sim), run_time=0.5)
        u += 0.5
        notall = Text("Not every matrix diagonalizes, but when it does powers simplify", font_size=22).shift(DOWN * 2.35)
        self.play(Write(notall), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[8] - u))
        u = 0.0

        self.play(FadeOut(notall), run_time=0.5)
        u += 0.5
        fin = Text("Eigenvectors expose the decoupled diagonal heart of A", font_size=26).shift(DOWN * 2.35)
        self.play(FadeIn(fin), run_time=0.55)
        u += 0.55
        self.wait(max(0.0, d[9] - u))

        self.play(FadeOut(fin), FadeOut(Dm), FadeOut(Pm), FadeOut(e1), FadeOut(title), run_time=0.55)
        self.wait(0.5)
