from manim import *


class PrologueScene191(Scene):
    D = [6.12, 5.76, 5.46, 5.4, 5.91, 5.3, 5.76, 6.02, 5.86, 5.91]

    def construct(self):
        d = self.D
        lines = ['Changing variables in an integral stretches or shrinks little patches of area.', 'A square cell in u v space maps to a curved parallelogram in x y space.', 'The Jacobian determinant measures that local area scaling factor.', 'When the Jacobian is large, a tiny u v box covers more x y area.', 'Near singular points the scaling can blow up, warning us to split domains.', 'Column heights still represent integrand values after the map.', 'Tracing a loop shows how boundaries deform under the coordinate change.', 'Gradients of the map rows form the matrix whose determinant is the Jacobian.', 'This factor replaces d x d y with the correct density in new coordinates.', 'Remember to include the absolute Jacobian inside the transformed integral.']

        def fcurve(x):
            return 0.22 * np.exp(-0.32 * x * x) + 0.18 * np.sin(0.75 * x)

        ax = Axes(
            x_range=[-3, 3, 1],
            y_range=[-2, 2, 1],
            x_length=5.1,
            y_length=2.75,
            axis_config={"include_tip": True},
        ).shift(LEFT * 2.45 + DOWN * 0.05)
        graph = ax.plot(fcurve, x_range=[-2.85, 2.85], color=BLUE)
        level = ax.plot(lambda x: fcurve(x) * 0.6 + 0.12, x_range=[-2.5, 2.5], color=TEAL)
        loop = ax.plot_parametric_curve(
            lambda t: (1.2 * np.cos(t), 0.5 * np.sin(t)),
            t_range=[0, TAU],
            color=YELLOW,
        )
        trail = ParametricFunction(
            lambda t: ax.c2p(0.85 * np.cos(t), 0.48 * np.sin(t)),
            t_range=[0, TAU],
            color=RED,
        )
        dot = Dot(ax.c2p(0.85, fcurve(0.85)), color=YELLOW)
        paddle = Line(LEFT * 0.28, RIGHT * 0.28, color=ORANGE).move_to(ax.c2p(0.1, fcurve(0.1)))
        cell = Square(side_length=0.42, color=GREEN, stroke_width=2).move_to(ax.c2p(0.35, 0.25))
        slab = Rectangle(width=0.48, height=1.05, color=TEAL, fill_opacity=0.35, stroke_width=1).move_to(
            ax.c2p(-0.9, 0.05)
        )
        patch = VGroup(
            Polygon(
                ax.c2p(0.15, 0.05),
                ax.c2p(0.95, 0.1),
                ax.c2p(0.9, 0.52),
                ax.c2p(0.2, 0.48),
                color=PURPLE,
                fill_opacity=0.32,
                stroke_width=1,
            )
        )
        cols = VGroup()
        for k in range(7):
            x0 = -2.35 + k * 0.68
            h = max(0.12, min(1.55, fcurve(x0 + 0.14) + 1.15))
            r = Rectangle(width=0.28, height=h, color=TEAL, fill_opacity=0.38, stroke_width=1)
            r.move_to(ax.c2p(x0 + 0.14, h / 2 - 1.0))
            cols.add(r)
        tan_x = Line(ax.c2p(-0.4, -0.9), ax.c2p(1.1, 0.95), color=MAROON, stroke_width=2)
        tan_y = Line(ax.c2p(-1.0, -0.2), ax.c2p(0.6, 1.0), color=MAROON, stroke_width=2)
        grad_arrow = Arrow(
            ax.c2p(0.0, 0.0),
            ax.c2p(1.15, 0.75),
            buff=0,
            color=GOLD,
            stroke_width=3,
        )
        u_arrow = Arrow(
            ax.c2p(0.0, 0.0),
            ax.c2p(0.95, 0.35),
            buff=0,
            color=GREEN,
            stroke_width=2,
        )
        field_a = Arrow(ax.c2p(-1.2, 0.3), ax.c2p(-0.5, 0.55), buff=0, color=RED)
        field_b = Arrow(ax.c2p(0.5, -0.4), ax.c2p(1.1, -0.1), buff=0, color=RED)
        flux_box = Rectangle(width=1.6, height=1.1, color=BLUE, stroke_width=2).move_to(ax.c2p(0.2, 0.1))
        arc_theta = Arc(radius=0.55, start_angle=0.2, angle=1.2, color=ORANGE).move_arc_center_to(ax.c2p(-0.3, -0.4))
        grid_pt = Dot(ax.c2p(-1.35, -0.75), color=GREEN)
        grid_pt2 = Dot(ax.c2p(0.45, -0.55), color=TEAL)
        grid_pt3 = Dot(ax.c2p(1.15, 0.45), color=GOLD)

        title_m = Text("Jacobian and area scaling", font_size=38, color=GOLD).to_edge(UP)
        cap = Text(lines[0], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)

        self.play(Write(title_m), run_time=0.5)
        self.play(Create(ax), Create(graph), run_time=0.65)
        self.play(FadeIn(cap), FadeIn(cell), run_time=0.55)
        self.wait(max(0, d[0] - 1.8))
        nxt = Text(lines[1], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), FadeIn(patch), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[1] - 0.55))
        nxt = Text(lines[2], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), Indicate(patch, scale_factor=1.05), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[2] - 0.55))
        nxt = Text(lines[3], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), Transform(cell, Polygon(ax.c2p(0.1, 0.0), ax.c2p(1.0, 0.2), ax.c2p(0.85, 0.65), ax.c2p(0.05, 0.45), color=GREEN, fill_opacity=0.25, stroke_width=2)), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[3] - 0.55))
        nxt = Text(lines[4], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), GrowFromCenter(cols), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[4] - 0.55))
        nxt = Text(lines[5], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), Indicate(graph, scale_factor=1.02), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[5] - 0.55))
        nxt = Text(lines[6], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), Create(trail), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[6] - 0.55))
        nxt = Text(lines[7], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), FadeIn(slab), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[7] - 0.55))
        nxt = Text(lines[8], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), Create(loop), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[8] - 0.55))
        nxt = Text(lines[9], font_size=26, color=WHITE).next_to(title_m, DOWN, buff=0.28)
        self.play(ReplacementTransform(cap, nxt), Indicate(graph, scale_factor=1.03), run_time=0.55)
        cap = nxt
        self.wait(max(0, d[9] - 0.55))
        self.wait(0.5)
