from manim import *


class SlopeSteepnessScene(Scene):
    D = [6.432, 7.08, 4.2, 6.624, 4.68, 6.6, 6.696, 7.776]

    def construct(self):
        d = self.D
        S = {
            "0": 0.65,
            "1": 0.65,
            "2": 0.65,
            "3": 0.65,
            "4": 0.65,
            "5": 0.7,
            "6": 0.65,
        }

        title = Text("Slope = steepness", font_size=44, color=GOLD).to_edge(UP, buff=0.4)
        hook = Text(
            "How fast the graph rises or falls\nas you move along the x-axis.",
            font_size=28,
            color=WHITE,
            line_spacing=1.2,
        ).move_to(ORIGIN)
        self.play(Write(title), run_time=1.8)
        self.play(FadeIn(hook, shift=UP * 0.2), run_time=2.0)
        self.wait(d[0] - 3.8)
        self.play(FadeOut(title), FadeOut(hook), run_time=S["0"])

        axes = Axes(
            x_range=[0, 6, 1],
            y_range=[-1, 4, 1],
            x_length=6.5,
            y_length=4.0,
            axis_config={"include_numbers": True, "font_size": 22},
        ).shift(UP * 0.2)
        ax_lbl = axes.get_axis_labels(x_label="x", y_label="y")
        flat = axes.plot(lambda x: 1.5, x_range=[0, 6], color=BLUE, stroke_width=3)
        lbl0 = Text("m = 0 (flat)", font_size=26, color=BLUE).next_to(axes.c2p(3, 1.5), UP, buff=0.25)
        self.play(Create(axes), Write(ax_lbl), run_time=2.2)
        self.play(Create(flat), Write(lbl0), run_time=2.0)
        self.wait(d[1] - 4.2)
        self.play(FadeOut(lbl0), run_time=S["1"])

        gentle = axes.plot(lambda x: 0.35 * x + 0.3, x_range=[0, 6], color=GREEN, stroke_width=3)
        lbl_g = Text("small positive slope", font_size=26, color=GREEN).to_edge(DOWN, buff=0.35)
        self.play(Create(gentle), FadeIn(lbl_g, shift=UP * 0.15), run_time=1.8)
        self.wait(d[2] - 1.8)
        self.play(FadeOut(lbl_g), run_time=S["2"])

        steep = axes.plot(lambda x: 1.1 * x + 0.2, x_range=[0, 3.2], color=ORANGE, stroke_width=3)
        lbl_s = Text("larger slope → steeper climb", font_size=26, color=ORANGE).to_edge(DOWN, buff=0.35)
        self.play(Create(steep), FadeIn(lbl_s, shift=UP * 0.15), run_time=2.2)
        self.wait(d[3] - 2.2)
        self.play(FadeOut(lbl_s), run_time=S["3"])

        neg = axes.plot(lambda x: -0.9 * x + 3.2, x_range=[0, 3.5], color=RED, stroke_width=3)
        lbl_n = Text("negative slope → downhill", font_size=26, color=RED).to_edge(DOWN, buff=0.35)
        self.play(Create(neg), FadeIn(lbl_n, shift=UP * 0.15), run_time=2.0)
        self.wait(d[4] - 2.0)
        self.play(FadeOut(lbl_n), run_time=S["4"])

        self.play(
            FadeOut(flat),
            FadeOut(gentle),
            FadeOut(steep),
            FadeOut(neg),
            run_time=1.0,
        )
        demo = axes.plot(lambda x: (2 / 3) * x + 1 / 3, x_range=[0.2, 5.5], color=YELLOW, stroke_width=3)
        ro = Text("Slope = rise ÷ run", font_size=32, color=GOLD).to_edge(DOWN, buff=0.3)
        self.play(Create(demo), FadeIn(ro, shift=UP * 0.2), run_time=2.0)
        self.wait(d[5] - 3.0)
        self.play(FadeOut(ro), run_time=S["5"])

        p1 = Dot(axes.c2p(1, 1), color=YELLOW, radius=0.08)
        p2 = Dot(axes.c2p(4, 3), color=YELLOW, radius=0.08)
        rise_ln = DashedLine(axes.c2p(4, 1), axes.c2p(4, 3), color=GREEN, stroke_width=3)
        run_ln = DashedLine(axes.c2p(1, 1), axes.c2p(4, 1), color=RED, stroke_width=3)
        rise_t = Text("rise", font_size=26, color=GREEN).next_to(rise_ln, RIGHT, buff=0.15)
        run_t = Text("run", font_size=26, color=RED).next_to(run_ln, DOWN, buff=0.15)
        self.play(Create(p1), Create(p2), run_time=1.2)
        self.play(Create(rise_ln), Create(run_ln), Write(rise_t), Write(run_t), run_time=2.2)
        self.wait(d[6] - 3.4)
        self.play(FadeOut(rise_t), FadeOut(run_t), run_time=S["6"])

        formula = MathTex(r"m = \frac{\mathrm{rise}}{\mathrm{run}}", font_size=40, color=GOLD).to_edge(UP, buff=0.5)
        take = Text(
            "Bigger |m| → steeper line.\nSame idea for any two points.",
            font_size=28,
            color=WHITE,
            line_spacing=1.15,
        ).move_to(DOWN * 1.0)
        self.play(Write(formula), FadeIn(take, shift=UP * 0.2), run_time=2.4)
        self.wait(d[7] - 2.4 - 1.0)
        self.play(
            FadeOut(formula),
            FadeOut(take),
            FadeOut(axes),
            FadeOut(ax_lbl),
            FadeOut(demo),
            FadeOut(p1),
            FadeOut(p2),
            FadeOut(rise_ln),
            FadeOut(run_ln),
            run_time=1.0,
        )
