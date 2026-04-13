from manim import *


class Pictograph233Scene(Scene):
    D = [6.73, 5.67, 5.15, 5.6, 5.45, 5.6, 5.9, 5.67, 5.0, 5.6]

    def construct(self):
        d = self.D
        star = Text("★", font_size=38, color=YELLOW)

        def row_of_stars(n, y):
            g = VGroup(*[star.copy() for _ in range(n)]).arrange(RIGHT, buff=0.25)
            g.move_to(np.array([-1.0, y, 0]))
            return g

        t0 = Text("Pictograph", font_size=46, color=ORANGE)
        self.play(Write(t0), run_time=1.0)
        self.wait(d[0] - 1.0)

        self.play(FadeOut(t0), run_time=0.5)
        t1 = Text("Pictures stand for counts", font_size=34, color=BLUE)
        self.play(FadeIn(t1), run_time=0.85)
        self.wait(d[1] - 0.85 - 0.5)

        self.play(FadeOut(t1), run_time=0.5)
        key_box = Rectangle(width=4.2, height=1.1, color=GOLD, stroke_width=3)
        key_box.to_edge(UP).shift(DOWN * 0.4)
        k1 = Text("Key:", font_size=32, color=WHITE).next_to(key_box.get_left(), RIGHT, buff=0.25).align_to(key_box, UP).shift(DOWN * 0.25)
        ks = Text("★", font_size=34, color=YELLOW).next_to(k1, RIGHT, buff=0.2)
        k2 = Text(" = 2 students", font_size=30, color=WHITE).next_to(ks, RIGHT, buff=0.15)
        self.play(Create(key_box), run_time=0.65)
        self.play(FadeIn(VGroup(k1, ks, k2)), run_time=0.85)
        self.wait(d[2] - 0.65 - 0.85 - 0.5)

        self.play(FadeOut(key_box), FadeOut(k1), FadeOut(ks), FadeOut(k2), run_time=0.5)
        m = Text("Mon", font_size=30, color=WHITE).move_to(np.array([-3.2, 1.2, 0]))
        r1 = row_of_stars(3, 1.2)
        eq1 = Text("3 × 2 = 6", font_size=32, color=GREEN).move_to(np.array([2.8, 1.2, 0]))
        self.play(FadeIn(m), run_time=0.55)
        self.play(FadeIn(r1), run_time=0.75)
        self.play(FadeIn(eq1), run_time=0.65)
        self.wait(d[3] - 0.5 - 0.55 - 0.75 - 0.65)

        self.play(FadeOut(m), FadeOut(r1), FadeOut(eq1), run_time=0.5)
        tu = Text("Tue", font_size=30, color=WHITE).move_to(np.array([-3.2, 0.2, 0]))
        r2 = row_of_stars(2, 0.2)
        eq2 = Text("2 × 2 = 4", font_size=32, color=GREEN).move_to(np.array([2.8, 0.2, 0]))
        self.play(FadeIn(tu), run_time=0.55)
        self.play(FadeIn(r2), run_time=0.75)
        self.play(FadeIn(eq2), run_time=0.65)
        self.wait(d[4] - 0.5 - 0.55 - 0.75 - 0.65)

        self.play(FadeOut(tu), FadeOut(r2), FadeOut(eq2), run_time=0.5)
        w = Text("Wed", font_size=30, color=WHITE).move_to(np.array([-3.2, -0.8, 0]))
        r3 = row_of_stars(4, -0.8)
        eq3 = Text("4 × 2 = 8", font_size=32, color=GREEN).move_to(np.array([2.8, -0.8, 0]))
        self.play(FadeIn(w), run_time=0.55)
        self.play(FadeIn(r3), run_time=0.75)
        self.play(FadeIn(eq3), run_time=0.65)
        self.wait(d[5] - 0.5 - 0.55 - 0.75 - 0.65)

        self.play(FadeOut(w), FadeOut(r3), FadeOut(eq3), run_time=0.5)
        tip = Text("Stars × key value = real count", font_size=32, color=TEAL)
        self.play(Write(tip), run_time=1.0)
        self.wait(d[6] - 1.0 - 0.5)

        self.play(FadeOut(tip), run_time=0.5)
        fun = Text("Picture graphs are fun!", font_size=38, color=PINK)
        self.play(FadeIn(fun), run_time=0.85)
        self.wait(d[7] - 0.85 - 0.5)

        self.play(FadeOut(fun), run_time=0.5)
        chk = Text("Always read the key first!", font_size=36, color=YELLOW)
        self.play(Write(chk), run_time=1.0)
        self.wait(d[8] - 1.0 - 0.5)

        self.play(FadeOut(chk), run_time=0.5)
        end = Text("Spot pictographs everywhere!", font_size=34, color=BLUE_B)
        self.play(FadeIn(end), run_time=0.85)
        self.wait(d[9] - 0.85 - 0.5)

        self.play(FadeOut(end), run_time=0.5)
        self.wait(0.5)
