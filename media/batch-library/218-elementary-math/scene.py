from manim import *


class CountToTwentyBlocksScene(Scene):
    D = [7.44, 5.95, 5.64, 5.71, 5.69, 5.07, 5.69, 5.45, 6.12, 5.55]

    def construct(self):
        d = self.D
        colors = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE, PINK, TEAL]

        title = Text("Count to 20!", font_size=44, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.5)
        self.wait(d[0] - 1.5)

        hint = Text("Add one block → say the next number!", font_size=28, color=GRAY_A)
        hint.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(hint), run_time=1.0)
        self.wait(d[1] - 1.0)

        stack = VGroup()
        base_down = 2.0
        cx = 2.8
        size = 0.38
        lab_pos = RIGHT * 3.2 + UP * 0.5

        def block_at(i):
            sq = Square(side_length=size, color=colors[i % len(colors)], fill_opacity=0.85, stroke_width=2)
            sq.move_to(LEFT * cx + DOWN * base_down + UP * (i * (size + 0.04)))
            return sq

        def grow_stack(a, b):
            return VGroup(*[block_at(i) for i in range(a, b)])

        ranges = [(0, 3), (3, 6), (6, 10), (10, 12), (12, 15), (15, 18), (18, 20)]
        seg_idx = 2
        n_lab = None
        for (a, b) in ranges:
            nb = grow_stack(a, b)
            new_tex = MathTex(str(b), font_size=56, color=WHITE).move_to(lab_pos)
            anims = [GrowFromCenter(nb[k]) for k in range(len(nb))]
            if n_lab is None:
                anims.append(FadeIn(new_tex))
                self.play(*anims, run_time=1.5)
            else:
                anims.append(ReplacementTransform(n_lab, new_tex))
                self.play(*anims, run_time=1.5)
            n_lab = new_tex
            stack.add(nb)
            self.wait(d[seg_idx] - 1.5)
            seg_idx += 1

        burst = Text("You counted to 20!", font_size=36, color=YELLOW)
        burst.next_to(VGroup(title, hint), DOWN, buff=0.5)
        self.play(FadeIn(burst), Indicate(n_lab, scale_factor=1.12), run_time=1.0)
        self.wait(d[9] - 2.0)
        self.play(
            FadeOut(VGroup(title, hint, burst, stack, n_lab)),
            run_time=0.5,
        )
        self.wait(0.5)
