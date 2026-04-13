from manim import *


class BasicShapesScene(Scene):
    D = [8.69, 6.87, 6.48, 6.15, 6.82, 6.17, 6.15, 6.65, 6.77, 5.62]

    def construct(self):
        d = self.D

        title = Text("Shape friends", font_size=44, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.5)
        self.wait(d[0] - 1.5)

        hello = Text("Circle, square, triangle, rectangle", font_size=28, color=YELLOW).next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(hello), run_time=1.5)
        self.wait(d[1] - 1.5)

        circ = Circle(radius=0.55, color=RED, stroke_width=4).shift(LEFT * 4.5 + DOWN * 0.2)
        c_lbl = Text("circle", font_size=26, color=RED).next_to(circ, DOWN, buff=0.35)
        c_tip = Text("round, no corners", font_size=22, color=GRAY_A).next_to(c_lbl, DOWN, buff=0.12)
        dot_c = Dot(circ.get_center(), color=WHITE, radius=0.06)
        self.play(Create(circ), FadeIn(c_lbl), FadeIn(c_tip), FadeIn(dot_c), run_time=1.5)
        self.wait(d[2] - 1.5)

        sq = Square(side_length=1.0, color=GREEN, stroke_width=4).shift(LEFT * 1.5 + DOWN * 0.2)
        s_lbl = Text("square", font_size=26, color=GREEN).next_to(sq, DOWN, buff=0.35)
        tick_h = Line(sq.get_left(), sq.get_right(), color=YELLOW, stroke_width=2)
        tick_v = Line(sq.get_top(), sq.get_bottom(), color=YELLOW, stroke_width=2)
        self.play(Create(sq), FadeIn(s_lbl), Create(tick_h), Create(tick_v), run_time=1.5)
        self.wait(d[3] - 1.5)

        tri = Polygon(LEFT * 0.2 + UP * 0.5, LEFT * 0.9 + DOWN * 0.45, RIGHT * 0.7 + DOWN * 0.45, color=ORANGE, stroke_width=4)
        tri.shift(RIGHT * 1.8 + DOWN * 0.1)
        t_lbl = Text("triangle", font_size=26, color=ORANGE).next_to(tri, DOWN, buff=0.4)
        self.play(Create(tri), FadeIn(t_lbl), run_time=1.5)
        self.wait(d[4] - 1.5)

        rect = Rectangle(width=1.4, height=0.85, color=PURPLE, stroke_width=4).shift(RIGHT * 4.5 + DOWN * 0.2)
        r_lbl = Text("rectangle", font_size=26, color=PURPLE).next_to(rect, DOWN, buff=0.35)
        self.play(Create(rect), FadeIn(r_lbl), run_time=1.5)
        self.wait(d[5] - 1.5)

        pair = Text("Opposite sides match on a rectangle", font_size=24, color=WHITE).to_edge(DOWN, buff=0.95)
        brace_w = Brace(rect, DOWN, color=GRAY_B)
        w_txt = MathTex("w", font_size=30).next_to(brace_w, DOWN, buff=0.1)
        self.play(FadeIn(pair), GrowFromCenter(brace_w), FadeIn(w_txt), run_time=1.5)
        self.wait(d[6] - 1.5)

        ang = Text("Corners are angles — square has four equal ones", font_size=22, color=TEAL).to_edge(DOWN, buff=0.9)
        self.play(ReplacementTransform(pair, ang), Indicate(sq, scale_factor=1.05), run_time=1.5)
        self.wait(d[7] - 1.5)

        rad_line = Line(circ.get_center(), circ.get_right(), color=PINK, stroke_width=3)
        rad_txt = Text("radius", font_size=22, color=PINK).next_to(rad_line, UP, buff=0.08)
        self.play(Create(rad_line), FadeIn(rad_txt), run_time=1.5)
        self.wait(d[8] - 1.5)

        build = Text("Shapes build our world!", font_size=30, color=GOLD).move_to(UP * 0.15)
        self.play(FadeIn(build), run_time=1.0)
        self.wait(d[9] - 2.0)
        self.play(
            FadeOut(
                VGroup(
                    title,
                    hello,
                    circ,
                    c_lbl,
                    c_tip,
                    dot_c,
                    sq,
                    s_lbl,
                    tick_h,
                    tick_v,
                    tri,
                    t_lbl,
                    rect,
                    r_lbl,
                    brace_w,
                    w_txt,
                    ang,
                    rad_line,
                    rad_txt,
                    build,
                )
            ),
            run_time=0.5,
        )
        self.wait(0.5)
