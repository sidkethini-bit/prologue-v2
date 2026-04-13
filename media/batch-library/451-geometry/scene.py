from manim import *
import numpy as np


class GenScene451(Scene):
    def construct(self):
        D = [7.82, 6.28, 6.0, 7.77, 7.32, 5.54, 9.26, 7.56] * 8
        A = np.array([-2.0, 1.0, 0.0])
        B = np.array([2.0, -1.0, 0.0])
        C = np.array([-2.0, -1.0, 0.0])
        Dpt = np.array([-1.2, 0.6, 0.0])
        title = Text(
            "Pythagorean theorem via similar triangles",
            font_size=28,
            color=GOLD,
        ).to_edge(UP)
        rt = 0.6
        self.play(Write(title), run_time=rt)
        self.wait(D[0] - rt)
        tri = Polygon(A, B, C, color=BLUE)
        la, lb, lc = (
            Text("A", font_size=24).next_to(A, UL, buff=0.12),
            Text("B", font_size=24).next_to(B, DR, buff=0.12),
            Text("C", font_size=24).next_to(C, DL, buff=0.12),
        )
        rs = 0.22
        sqc = Square(side_length=rs, color=YELLOW).move_to(C + rs / 2 * RIGHT + rs / 2 * UP)
        rt = 1.0
        self.play(Create(tri), Write(la), Write(lb), Write(lc), Create(sqc), run_time=rt)
        self.wait(D[1] - rt)
        alt = DashedLine(C, Dpt, color=RED)
        ld = Text("D", font_size=24).next_to(Dpt, UR, buff=0.1)
        rt = 0.8
        self.play(Create(alt), Write(ld), run_time=rt)
        self.wait(D[2] - rt)
        sim = Text("△ACD ~ △CBD ~ △ABC", font_size=24).to_edge(DOWN, buff=0.35)
        rt = 0.9
        self.play(Write(sim), run_time=rt)
        self.wait(D[3] - rt)
        f1 = MathTex(r"AC^2 = AD \cdot AB", font_size=28).to_edge(DOWN, buff=0.4)
        rt = 0.9
        self.play(FadeOut(sim), Write(f1), run_time=rt)
        self.wait(D[4] - rt)
        f2 = MathTex(r"BC^2 = BD \cdot AB", font_size=28).to_edge(DOWN, buff=0.4)
        rt = 0.9
        self.play(FadeOut(f1), Write(f2), run_time=rt)
        self.wait(D[5] - rt)
        f3 = MathTex(r"AC^2 + BC^2 = AB(AD+BD) = AB^2", font_size=26).to_edge(DOWN, buff=0.35)
        prev = VGroup(tri, la, lb, lc, sqc, alt, ld, f3)
        rt = 1.0
        self.play(FadeOut(f2), Write(f3), run_time=rt)
        self.wait(D[6] - rt)
        kt = Text("Key Takeaway", font_size=28, color=GOLD).to_edge(UP)
        ktb = Text(
            "Altitude to the hypotenuse splits a right triangle into similar pieces,\n"
            "yielding AC² + BC² = AB².",
            font_size=22,
        )
        rt = 1.0
        self.play(FadeOut(prev), FadeOut(title), Write(kt), FadeIn(ktb), run_time=rt)
        self.wait(D[7] - rt)
        self.wait(5)
