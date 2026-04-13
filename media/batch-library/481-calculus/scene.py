from manim import *


class VolumeDiskVsShellScene(Scene):
    D = [6.94, 7.15, 6.77, 6.24, 5.88, 5.47, 6.41, 7.27, 6.87, 7.49]
    SIL = {str(i): 0.65 for i in range(9)}

    def seg_done(self, i, d, elapsed, *to_fade):
        sil = self.SIL.get(str(i))
        fade_rt = 0.55 if sil is None else 0.65
        if sil is None:
            if to_fade:
                self.wait(max(0.0, d[i] - elapsed - fade_rt))
                self.play(FadeOut(VGroup(*to_fade)), run_time=fade_rt)
            else:
                self.wait(max(0.0, d[i] - elapsed))
        else:
            self.wait(max(0.0, d[i] - elapsed - fade_rt))
            if to_fade:
                self.play(FadeOut(VGroup(*to_fade)), run_time=fade_rt)
            else:
                self.wait(fade_rt)

    def construct(self):
        d = self.D

        e = 0.0
        title = Text("Volumes of revolution: disk vs shell", font_size=34, color=GOLD).to_edge(UP, buff=0.28)
        self.play(Write(title), run_time=0.85)
        e += 0.85
        self.seg_done(0, d, e, title)

        e = 0.0
        region = Polygon(LEFT * 0.2 + DOWN * 0.8, RIGHT * 1.8 + DOWN * 0.8, RIGHT * 1.8 + UP * 1.2, LEFT * 0.2 + UP * 0.2, color=BLUE, fill_opacity=0.35, stroke_width=3)
        region.shift(LEFT * 2.6)
        axh = Arrow(region.get_corner(DL), region.get_corner(DL) + DOWN * 0.5, buff=0, color=WHITE)
        wx = Text("x", font_size=24, color=WHITE).next_to(axh, DOWN, buff=0.08)
        self.play(FadeIn(region), run_time=0.75)
        e += 0.75
        cap = Text("Spin a region about an axis", font_size=28, color=WHITE).to_edge(DOWN, buff=0.32)
        self.play(Write(cap), Create(axh), Write(wx), run_time=0.85)
        e += 0.85
        self.seg_done(1, d, e, cap, axh, wx)

        e = 0.0
        disk_demo = VGroup()
        for k in range(3):
            c = Circle(radius=0.22 + k * 0.12, color=YELLOW, stroke_width=2).shift(RIGHT * 2.2 + UP * (k * 0.35 - 0.35))
            disk_demo.add(c)
        self.play(LaggedStart(*[Create(c) for c in disk_demo], lag_ratio=0.35), run_time=1.0)
        e += 1.0
        dlab = Text("Disk slices ⊥ axis", font_size=24, color=YELLOW).next_to(disk_demo, RIGHT, buff=0.25)
        self.play(Write(dlab), run_time=0.7)
        e += 0.7
        self.seg_done(2, d, e, dlab)

        e = 0.0
        hole = Annulus(inner_radius=0.35, outer_radius=0.55, color=ORANGE, stroke_width=3, fill_opacity=0.25).shift(RIGHT * 2.0 + DOWN * 1.45)
        self.play(Create(hole), run_time=0.85)
        e += 0.85
        wlab = Text("Washer if a hole remains", font_size=24, color=ORANGE).next_to(hole, DOWN, buff=0.25)
        self.play(Write(wlab), run_time=0.7)
        e += 0.7
        self.seg_done(3, d, e, hole, wlab)

        e = 0.0
        shell = Annulus(inner_radius=0.52, outer_radius=0.58, color=GREEN, stroke_width=3, fill_opacity=0.35).shift(RIGHT * 0.15)
        hline = DashedLine(shell.get_top(), shell.get_bottom(), color=GREEN)
        shg = VGroup(shell, hline)
        self.play(Create(shell), Create(hline), run_time=0.9)
        e += 0.9
        slab = Text("Shell: thin sleeve || axis", font_size=24, color=GREEN).move_to(DOWN * 2.25)
        self.play(Write(slab), run_time=0.7)
        e += 0.7
        self.seg_done(4, d, e, shg, slab)

        e = 0.0
        vol = MathTex(r"\approx 2\pi r \cdot h \cdot \Delta r", font_size=30, color=TEAL).move_to(UP * 2.25)
        self.play(Write(vol), run_time=0.9)
        e += 0.9
        self.seg_done(5, d, e, vol)

        e = 0.0
        same = Text("Disk and shell views describe the same solid", font_size=26, color=WHITE).to_edge(DOWN, buff=0.3)
        self.play(Write(same), run_time=0.85)
        e += 0.85
        self.play(Indicate(disk_demo, scale_factor=1.05), Indicate(shell, scale_factor=1.08), run_time=0.9)
        e += 0.9
        self.seg_done(6, d, e, same)

        e = 0.0
        pick = Text("Pick shells when height is easy in the radial variable", font_size=24, color=YELLOW).move_to(UP * 2.15)
        self.play(Write(pick), run_time=0.85)
        e += 0.85
        self.seg_done(7, d, e, pick)

        e = 0.0
        pick2 = Text("Pick disks when radii are easy along the axis", font_size=24, color=YELLOW).move_to(UP * 1.55)
        self.play(Write(pick2), run_time=0.85)
        e += 0.85
        self.seg_done(8, d, e, pick2)

        e = 0.0
        fin = Text("Same volume — two bookkeeping integrals.", font_size=30, color=GOLD).move_to(ORIGIN + DOWN * 0.05)
        self.play(FadeIn(fin), run_time=0.8)
        e += 0.8
        self.play(Indicate(region, scale_factor=1.04), run_time=0.8)
        e += 0.8
        self.seg_done(9, d, e, fin)
        self.wait(0.5)
