"""
Pre-built Manim animation scenes for common mathematical concepts.
Each scene class corresponds to a named concept teachers can select.
"""
from manim import *


# ──────────────────────────────────────────────────────────────────────────────
# Pythagorean Theorem
# ──────────────────────────────────────────────────────────────────────────────
class PythagoreanTheoremScene(Scene):
    def construct(self):
        title = Text("Pythagorean Theorem", font_size=42, weight=BOLD)
        subtitle = Text("a² + b² = c²", font_size=28, color=YELLOW)
        VGroup(title, subtitle).arrange(DOWN, buff=0.3).to_edge(UP)
        self.play(Write(title), run_time=1)
        self.play(FadeIn(subtitle, shift=DOWN * 0.3))
        self.wait(0.5)

        # Draw right triangle
        a, b = 3, 4
        c = (a**2 + b**2) ** 0.5
        scale = 0.9

        A = np.array([-a * scale / 2, -b * scale / 2, 0])
        B = np.array([a * scale / 2, -b * scale / 2, 0])
        C = np.array([-a * scale / 2, b * scale / 2, 0])

        tri = Polygon(A, B, C, color=WHITE, stroke_width=3)
        right_angle = RightAngle(
            Line(A, B), Line(A, C), length=0.25, color=WHITE
        )

        label_a = MathTex("a = 3", color=BLUE).next_to(
            Line(A, B).get_center(), DOWN, buff=0.2
        )
        label_b = MathTex("b = 4", color=GREEN).next_to(
            Line(A, C).get_center(), LEFT, buff=0.2
        )
        label_c = MathTex("c = 5", color=RED).next_to(
            Line(B, C).get_center(), RIGHT + UP, buff=0.15
        )

        self.play(Create(tri), Create(right_angle))
        self.play(Write(label_a), Write(label_b), Write(label_c))
        self.wait(0.5)

        # Draw squares on each side
        sq_a = Square(side_length=a * scale, color=BLUE, fill_opacity=0.3, fill_color=BLUE)
        sq_a.next_to(Line(A, B), DOWN, buff=0)
        sq_b = Square(side_length=b * scale, color=GREEN, fill_opacity=0.3, fill_color=GREEN)
        sq_b.next_to(Line(A, C), LEFT, buff=0)

        area_a = MathTex("a^2 = 9", color=BLUE).move_to(sq_a.get_center())
        area_b = MathTex("b^2 = 16", color=GREEN).move_to(sq_b.get_center())

        self.play(FadeIn(sq_a), FadeIn(sq_b))
        self.play(Write(area_a), Write(area_b))
        self.wait(0.5)

        # Final equation
        eq = MathTex(
            "9 + 16 = 25 \\Rightarrow c = 5",
            color=YELLOW,
            font_size=36,
        ).to_edge(DOWN, buff=0.5)
        self.play(Write(eq))
        self.wait(2)


# ──────────────────────────────────────────────────────────────────────────────
# Trigonometry (Unit Circle)
# ──────────────────────────────────────────────────────────────────────────────
class TrigUnitCircleScene(Scene):
    def construct(self):
        title = Text("Unit Circle & Trigonometry", font_size=36, weight=BOLD).to_edge(UP)
        self.play(Write(title))

        axes = Axes(
            x_range=[-1.6, 1.6, 0.5],
            y_range=[-1.6, 1.6, 0.5],
            x_length=5,
            y_length=5,
            axis_config={"color": GREY},
        ).shift(LEFT * 1.5)

        circle = Circle(radius=axes.x_length / 3.2, color=WHITE, stroke_width=2).move_to(axes.get_origin())
        self.play(Create(axes), Create(circle))

        angle_tracker = ValueTracker(PI / 6)

        def get_point():
            t = angle_tracker.get_value()
            return axes.c2p(np.cos(t), np.sin(t))

        dot = always_redraw(lambda: Dot(get_point(), color=YELLOW, radius=0.1))
        radius_line = always_redraw(
            lambda: Line(axes.get_origin(), get_point(), color=YELLOW, stroke_width=2)
        )

        def get_cos_line():
            t = angle_tracker.get_value()
            return Line(
                axes.c2p(np.cos(t), 0),
                axes.c2p(np.cos(t), np.sin(t)),
                color=RED,
                stroke_width=2,
            )

        def get_sin_line():
            t = angle_tracker.get_value()
            return Line(axes.get_origin(), axes.c2p(np.cos(t), 0), color=BLUE, stroke_width=2)

        sin_line = always_redraw(get_cos_line)
        cos_line = always_redraw(get_sin_line)

        self.play(Create(dot), Create(radius_line), Create(sin_line), Create(cos_line))

        # Labels on side
        labels = VGroup(
            MathTex(r"\cos(\theta)", color=BLUE).scale(0.8),
            MathTex(r"\sin(\theta)", color=RED).scale(0.8),
            MathTex(r"x^2 + y^2 = 1", color=WHITE).scale(0.8),
        ).arrange(DOWN, buff=0.4).to_edge(RIGHT).shift(UP * 0.5)
        self.play(Write(labels))

        # Animate angle rotating
        self.play(angle_tracker.animate.set_value(2 * PI - 0.01), run_time=4, rate_func=linear)
        self.wait(1)


# ──────────────────────────────────────────────────────────────────────────────
# Derivative (Tangent Line to Curve)
# ──────────────────────────────────────────────────────────────────────────────
class DerivativeScene(Scene):
    def construct(self):
        title = Text("Derivative as Slope of Tangent Line", font_size=32, weight=BOLD).to_edge(UP)
        self.play(Write(title))

        axes = Axes(
            x_range=[-2, 4, 1],
            y_range=[-1, 10, 2],
            x_length=7,
            y_length=5,
            axis_config={"include_numbers": True, "color": GREY},
        ).shift(DOWN * 0.5)

        # f(x) = x^2
        curve = axes.plot(lambda x: x**2, color=BLUE, stroke_width=3)
        curve_label = axes.get_graph_label(curve, label=MathTex("f(x) = x^2"), x_val=2.5, direction=UP)

        self.play(Create(axes), Create(curve), Write(curve_label))

        x_tracker = ValueTracker(1)

        def get_tangent():
            x0 = x_tracker.get_value()
            slope = 2 * x0  # f'(x) = 2x
            y0 = x0**2
            return axes.plot(
                lambda x: slope * (x - x0) + y0,
                x_range=[x0 - 1.2, x0 + 1.2],
                color=RED,
                stroke_width=2,
            )

        tangent_line = always_redraw(get_tangent)
        tan_dot = always_redraw(
            lambda: Dot(axes.c2p(x_tracker.get_value(), x_tracker.get_value() ** 2), color=YELLOW)
        )

        slope_label = always_redraw(
            lambda: MathTex(
                f"f'({x_tracker.get_value():.1f}) = {2*x_tracker.get_value():.1f}",
                color=RED,
                font_size=30,
            ).to_corner(DR).shift(UP)
        )

        self.play(Create(tangent_line), Create(tan_dot), Write(slope_label))
        self.play(x_tracker.animate.set_value(3), run_time=3, rate_func=smooth)
        self.play(x_tracker.animate.set_value(0.5), run_time=2, rate_func=smooth)
        self.play(x_tracker.animate.set_value(2), run_time=2, rate_func=smooth)
        self.wait(1)


# ──────────────────────────────────────────────────────────────────────────────
# Limits
# ──────────────────────────────────────────────────────────────────────────────
class LimitScene(Scene):
    def construct(self):
        title = Text("The Concept of a Limit", font_size=36, weight=BOLD).to_edge(UP)
        self.play(Write(title))

        axes = Axes(
            x_range=[-1, 4, 1],
            y_range=[-1, 6, 1],
            x_length=7,
            y_length=5,
            axis_config={"include_numbers": True, "color": GREY},
        ).shift(DOWN * 0.3)

        # f(x) = (x^2 - 4) / (x - 2) which simplifies to x+2 for x != 2
        def f(x):
            if abs(x - 2) < 1e-6:
                return None
            return (x**2 - 4) / (x - 2)

        curve = axes.plot(f, x_range=[-0.9, 1.95], color=BLUE, stroke_width=3)
        curve2 = axes.plot(f, x_range=[2.05, 3.9], color=BLUE, stroke_width=3)
        hole = Circle(radius=0.08, color=BLUE, stroke_width=2, fill_color=BLACK, fill_opacity=1).move_to(
            axes.c2p(2, 4)
        )

        self.play(Create(axes), Create(curve), Create(curve2), Create(hole))

        # Approach label
        eq = MathTex(
            r"f(x) = \frac{x^2 - 4}{x - 2}",
            font_size=32,
        ).to_corner(UR).shift(LEFT * 0.5 + DOWN * 0.5)
        self.play(Write(eq))

        # Animate x approaching 2
        x_tracker = ValueTracker(0.5)
        arrow = always_redraw(
            lambda: Arrow(
                axes.c2p(x_tracker.get_value(), 0),
                axes.c2p(x_tracker.get_value(), f(x_tracker.get_value()) or 4),
                color=YELLOW,
                buff=0.05,
                stroke_width=2,
                max_tip_length_to_length_ratio=0.15,
            )
        )
        x_label = always_redraw(
            lambda: MathTex(f"x = {x_tracker.get_value():.2f}", color=YELLOW, font_size=28).to_corner(DL)
        )
        self.play(Create(arrow), Write(x_label))
        self.play(x_tracker.animate.set_value(1.9), run_time=2.5, rate_func=smooth)

        limit_label = MathTex(r"\lim_{x \to 2} f(x) = 4", color=GREEN, font_size=36).to_corner(DR)
        self.play(Write(limit_label))
        self.wait(1.5)


# ──────────────────────────────────────────────────────────────────────────────
# Area Under a Curve (Integration)
# ──────────────────────────────────────────────────────────────────────────────
class IntegrationScene(Scene):
    def construct(self):
        title = Text("Area Under a Curve (Integration)", font_size=32, weight=BOLD).to_edge(UP)
        self.play(Write(title))

        axes = Axes(
            x_range=[0, 4, 1],
            y_range=[0, 10, 2],
            x_length=7,
            y_length=5,
            axis_config={"include_numbers": True, "color": GREY},
        ).shift(DOWN * 0.4)

        curve = axes.plot(lambda x: x**2, x_range=[0, 3.5], color=BLUE, stroke_width=3)
        curve_label = axes.get_graph_label(curve, label=MathTex("f(x) = x^2"), x_val=3, direction=UP)

        self.play(Create(axes), Create(curve), Write(curve_label))
        self.wait(0.5)

        # Show Riemann rectangles → fill
        n_tracker = ValueTracker(4)

        def get_rects():
            n = int(n_tracker.get_value())
            return axes.get_riemann_rectangles(
                curve,
                x_range=[0, 3],
                dx=3 / n,
                color=[BLUE, GREEN],
                fill_opacity=0.5,
                stroke_width=0.5,
            )

        rects = always_redraw(get_rects)
        self.play(FadeIn(rects))

        n_label = always_redraw(
            lambda: Text(f"n = {int(n_tracker.get_value())} rectangles", font_size=24, color=YELLOW).to_corner(DR)
        )
        self.play(Write(n_label))
        self.play(n_tracker.animate.set_value(40), run_time=3, rate_func=smooth)

        result = MathTex(
            r"\int_0^3 x^2\, dx = \frac{x^3}{3}\Big|_0^3 = 9",
            color=GREEN,
            font_size=30,
        ).to_corner(DL)
        self.play(Write(result))
        self.wait(2)


# ──────────────────────────────────────────────────────────────────────────────
# Quadratic Formula
# ──────────────────────────────────────────────────────────────────────────────
class QuadraticFormulaScene(Scene):
    def construct(self):
        title = Text("Quadratic Formula", font_size=40, weight=BOLD).to_edge(UP)
        self.play(Write(title))

        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-5, 10, 2],
            x_length=7,
            y_length=5,
            axis_config={"include_numbers": True, "color": GREY},
        ).shift(DOWN * 0.4)

        # a=1, b=-1, c=-6 → roots at x=3 and x=-2
        a, b, c = 1, -1, -6
        curve = axes.plot(lambda x: a * x**2 + b * x + c, color=BLUE, stroke_width=3)
        label = axes.get_graph_label(
            curve, label=MathTex("x^2 - x - 6"), x_val=2.5, direction=UP
        )

        self.play(Create(axes), Create(curve), Write(label))

        # Roots
        r1, r2 = 3, -2
        dot1 = Dot(axes.c2p(r1, 0), color=YELLOW, radius=0.1)
        dot2 = Dot(axes.c2p(r2, 0), color=YELLOW, radius=0.1)
        lbl1 = MathTex("x = 3", color=YELLOW, font_size=24).next_to(dot1, UP, buff=0.15)
        lbl2 = MathTex("x = -2", color=YELLOW, font_size=24).next_to(dot2, UP, buff=0.15)

        self.play(FadeIn(dot1, dot2), Write(lbl1), Write(lbl2))

        formula = MathTex(
            r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}",
            font_size=36,
            color=GREEN,
        ).to_corner(DR).shift(UP * 0.5)
        self.play(Write(formula))
        self.wait(2)


# ──────────────────────────────────────────────────────────────────────────────
# Vectors & Linear Combination
# ──────────────────────────────────────────────────────────────────────────────
class VectorScene(Scene):
    def construct(self):
        title = Text("Vectors & Linear Combination", font_size=36, weight=BOLD).to_edge(UP)
        self.play(Write(title))

        plane = NumberPlane(
            x_range=[-4, 6, 1],
            y_range=[-2, 5, 1],
            background_line_style={"stroke_opacity": 0.3},
        )
        self.play(Create(plane))

        v1 = Vector([2, 1], color=BLUE)
        v2 = Vector([1, 2], color=RED)
        sum_v = Vector([3, 3], color=GREEN)

        l1 = MathTex(r"\vec{v_1} = (2, 1)", color=BLUE, font_size=28).to_corner(UR).shift(DOWN * 0.5)
        l2 = MathTex(r"\vec{v_2} = (1, 2)", color=RED, font_size=28).next_to(l1, DOWN, buff=0.3)
        l3 = MathTex(r"\vec{v_1} + \vec{v_2} = (3, 3)", color=GREEN, font_size=28).next_to(l2, DOWN, buff=0.3)

        self.play(GrowArrow(v1), Write(l1))
        self.play(GrowArrow(v2), Write(l2))

        # Show parallelogram
        dashed_v2_from_tip = DashedLine(v1.get_end(), v1.get_end() + [1, 2, 0], color=RED, stroke_opacity=0.5)
        dashed_v1_from_tip = DashedLine(v2.get_end(), v2.get_end() + [2, 1, 0], color=BLUE, stroke_opacity=0.5)

        self.play(Create(dashed_v2_from_tip), Create(dashed_v1_from_tip))
        self.play(GrowArrow(sum_v), Write(l3))
        self.wait(2)


# ──────────────────────────────────────────────────────────────────────────────
# Exponential Growth
# ──────────────────────────────────────────────────────────────────────────────
class ExponentialGrowthScene(Scene):
    def construct(self):
        title = Text("Exponential Growth vs. Linear", font_size=34, weight=BOLD).to_edge(UP)
        self.play(Write(title))

        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 30, 5],
            x_length=7,
            y_length=5,
            axis_config={"include_numbers": True, "color": GREY},
        ).shift(DOWN * 0.3)

        linear = axes.plot(lambda x: 5 * x, x_range=[0, 5], color=BLUE, stroke_width=3)
        exponential = axes.plot(lambda x: 2**x, x_range=[0, 4.9], color=RED, stroke_width=3)

        l_label = axes.get_graph_label(linear, label=MathTex("f(x) = 5x", color=BLUE), x_val=3.5, direction=UP)
        e_label = axes.get_graph_label(
            exponential, label=MathTex("g(x) = 2^x", color=RED), x_val=4.5, direction=UP
        )

        self.play(Create(axes))
        self.play(Create(linear), Write(l_label), run_time=1.5)
        self.play(Create(exponential), Write(e_label), run_time=1.5)

        note = Text(
            "Exponential growth overtakes linear growth!", font_size=22, color=YELLOW
        ).to_edge(DOWN, buff=0.4)
        self.play(Write(note))
        self.wait(2)


# ──────────────────────────────────────────────────────────────────────────────
# Probability - Binomial Distribution
# ──────────────────────────────────────────────────────────────────────────────
class BinomialDistributionScene(Scene):
    def construct(self):
        from math import comb

        title = Text("Binomial Distribution (n=10, p=0.5)", font_size=30, weight=BOLD).to_edge(UP)
        self.play(Write(title))

        n, p = 10, 0.5
        probs = [comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(n + 1)]

        ax = Axes(
            x_range=[-0.5, 10.5, 1],
            y_range=[0, max(probs) * 1.2, 0.05],
            x_length=8,
            y_length=4.5,
            axis_config={"include_numbers": True, "color": GREY},
        ).shift(DOWN * 0.4)

        bars = VGroup()
        for k, prob in enumerate(probs):
            x0 = ax.c2p(k - 0.35, 0)
            x1 = ax.c2p(k + 0.35, prob)
            bar = Rectangle(
                width=x1[0] - x0[0],
                height=x1[1] - x0[1],
                color=BLUE,
                fill_opacity=0.75,
                stroke_width=1,
            ).move_to([(x0[0] + x1[0]) / 2, (x0[1] + x1[1]) / 2, 0])
            bars.add(bar)

        self.play(Create(ax))
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.05), run_time=2)

        formula = MathTex(
            r"P(X=k) = \binom{n}{k} p^k (1-p)^{n-k}",
            color=YELLOW,
            font_size=28,
        ).to_corner(DR).shift(UP * 0.2)
        self.play(Write(formula))
        self.wait(2)


# ──────────────────────────────────────────────────────────────────────────────
# Registry: name → (SceneClass, description, category)
# ──────────────────────────────────────────────────────────────────────────────
SCENE_REGISTRY = {
    "pythagorean_theorem": {
        "class": "PythagoreanTheoremScene",
        "title": "Pythagorean Theorem",
        "description": "Visualize a² + b² = c² with squares drawn on each side of a right triangle.",
        "category": "Geometry",
        "level": "Middle School",
    },
    "trig_unit_circle": {
        "class": "TrigUnitCircleScene",
        "title": "Unit Circle & Trigonometry",
        "description": "Animate the unit circle with sin and cos components as the angle rotates.",
        "category": "Trigonometry",
        "level": "High School",
    },
    "derivative": {
        "class": "DerivativeScene",
        "title": "Derivative as Tangent Slope",
        "description": "Show how the derivative represents the slope of the tangent line at any point.",
        "category": "Calculus",
        "level": "High School / College",
    },
    "limit": {
        "class": "LimitScene",
        "title": "The Concept of a Limit",
        "description": "Approach a point on a curve from both sides to understand limits intuitively.",
        "category": "Calculus",
        "level": "High School / College",
    },
    "integration": {
        "class": "IntegrationScene",
        "title": "Area Under a Curve",
        "description": "Show Riemann rectangles converging to the exact integral as n → ∞.",
        "category": "Calculus",
        "level": "High School / College",
    },
    "quadratic_formula": {
        "class": "QuadraticFormulaScene",
        "title": "Quadratic Formula",
        "description": "Plot a parabola and show how the quadratic formula finds its roots.",
        "category": "Algebra",
        "level": "Middle / High School",
    },
    "vectors": {
        "class": "VectorScene",
        "title": "Vectors & Linear Combination",
        "description": "Visualize vector addition using the parallelogram rule.",
        "category": "Linear Algebra",
        "level": "High School / College",
    },
    "exponential_growth": {
        "class": "ExponentialGrowthScene",
        "title": "Exponential vs. Linear Growth",
        "description": "Compare how exponential growth eventually dwarfs linear growth.",
        "category": "Algebra",
        "level": "Middle / High School",
    },
    "binomial_distribution": {
        "class": "BinomialDistributionScene",
        "title": "Binomial Distribution",
        "description": "Animate the binomial probability distribution as a bar chart.",
        "category": "Statistics",
        "level": "High School / College",
    },
}
