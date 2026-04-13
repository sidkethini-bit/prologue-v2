from manim import *
import numpy as np


class CLTDiceAverageScene(Scene):
    D = [6.408, 6.768, 5.712, 6.672, 5.808, 6.240, 5.832, 6.408, 6.360, 6.816]

    def wseg(self, i, e):
        self.wait(max(0.0, self.D[i] - e))
        if i < len(self.D) - 1:
            self.wait(0.65)

    def hist_group(self, ax, n_dice, rng, bins=22):
        s = rng.integers(1, 7, size=(3200, n_dice)).mean(axis=1)
        counts, edges = np.histogram(s, bins=bins, range=(1.0, 6.0))
        mx = max(int(counts.max()), 1)
        g = VGroup()
        for i, c in enumerate(counts):
            if c < 1:
                continue
            xc = (edges[i] + edges[i + 1]) / 2
            fr = c / mx * 2.2
            base = ax.c2p(xc, 0)
            top = ax.c2p(xc, fr)
            hgt = top[1] - base[1]
            r = Rectangle(width=(edges[1] - edges[0]) * 0.85, height=hgt, fill_opacity=0.7, stroke_width=1, color=BLUE)
            r.move_to((base + top) / 2)
            g.add(r)
        return g

    def construct(self):
        rng = np.random.default_rng(0)
        ax = Axes(
            x_range=[1, 6, 0.5],
            y_range=[0, 2.4, 0.5],
            x_length=8,
            y_length=3.0,
            axis_config={"include_tip": True, "stroke_width": 2},
        ).shift(DOWN * 0.35)

        e = 0.0
        title = Text("Central Limit Theorem: averages of dice", font_size=30, color=GOLD).to_edge(UP, buff=0.15)
        self.play(Write(title), run_time=0.6)
        e += 0.6
        self.wseg(0, e)

        e = 0.0
        h1 = self.hist_group(ax, 1, rng)
        self.play(Create(ax), run_time=0.65)
        e += 0.65
        self.play(*[GrowFromCenter(b) for b in h1], run_time=0.85)
        e += 0.85
        self.wseg(1, e)

        e = 0.0
        h2 = self.hist_group(ax, 2, rng)
        self.play(FadeOut(h1), FadeIn(h2), run_time=0.85)
        e += 0.85
        self.wseg(2, e)

        e = 0.0
        h5 = self.hist_group(ax, 5, rng, bins=26)
        self.play(FadeOut(h2), FadeIn(h5), run_time=0.85)
        e += 0.85
        self.wseg(3, e)

        e = 0.0
        se = MathTex(r"\text{SE} \propto 1/\sqrt{n}", font_size=32).to_edge(DOWN, buff=0.3)
        self.play(Write(se), run_time=0.55)
        e += 0.55
        self.wseg(4, e)

        e = 0.0
        h20 = self.hist_group(ax, 20, rng, bins=28)
        self.play(FadeOut(h5), FadeIn(h20), run_time=0.85)
        e += 0.85
        self.wseg(5, e)

        e = 0.0
        sig = float(np.sqrt((35 / 12) / 20))

        def gn(x):
            return 2.0 * np.exp(-0.5 * ((x - 3.5) / sig) ** 2)

        bell = ax.plot(gn, x_range=[1.2, 5.8], color=YELLOW, stroke_width=4)
        self.play(Create(bell), run_time=0.65)
        e += 0.65
        self.wseg(6, e)

        e = 0.0
        cap = Text("Single die stays flat; means become bell-shaped", font_size=24, color=WHITE).to_edge(DOWN, buff=0.2)
        self.play(FadeOut(se), Write(cap), run_time=0.55)
        e += 0.55
        self.wseg(7, e)

        e = 0.0
        cap2 = Text("Averaging smooths discrete uniform draws", font_size=24, color=TEAL).move_to(cap)
        self.play(Transform(cap, cap2), run_time=0.55)
        e += 0.55
        self.play(Indicate(bell, scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(8, e)

        e = 0.0
        fin = Text("CLT explains normal-shaped means in practice", font_size=26, color=GOLD).move_to(cap)
        self.play(Transform(cap, fin), run_time=0.55)
        e += 0.55
        self.play(Indicate(VGroup(h20, bell), scale_factor=1.02), run_time=0.55)
        e += 0.55
        self.wseg(9, e)
        self.wait(0.5)
