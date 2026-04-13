from manim import *


class ConditionalIfThenScene(Scene):
    D = [6.83, 5.17, 6.6, 5.85, 7.27, 5.62, 4.72, 5.77]

    def construct(self):
        d = self.D
        title = Text("If-then: conditional statements", font_size=38, color=BLUE)
        self.play(Write(title), run_time=1.7)
        self.wait(d[0] - 1.7)

        self.play(FadeOut(title), run_time=0.35)
        form = Text("If hypothesis, then conclusion", font_size=32).to_edge(UP)
        self.play(Write(form), run_time=1.25)
        self.wait(d[1] - 1.6)

        inbox = Rectangle(width=1.6, height=1.0, color=TEAL, fill_opacity=0.15).shift(LEFT * 2.5)
        outbox = Rectangle(width=1.6, height=1.0, color=MAROON, fill_opacity=0.15).shift(RIGHT * 2.5)
        in_l = Text("input", font_size=26).move_to(inbox.get_center())
        out_l = Text("output", font_size=26).move_to(outbox.get_center())
        ar = Arrow(inbox.get_right() + RIGHT * 0.05, outbox.get_left() + LEFT * 0.05, buff=0, color=YELLOW)
        self.play(Create(inbox), Create(outbox), Write(in_l), Write(out_l), GrowArrow(ar), run_time=1.6)
        self.wait(d[2] - 1.6)

        ok = Text("hypothesis true", font_size=24, color=GREEN).next_to(inbox, DOWN, buff=0.25)
        self.play(Write(ok), run_time=0.9)
        self.play(Indicate(outbox, color=GREEN), run_time=0.65)
        self.wait(d[3] - 0.9 - 0.65)

        bad = Text("hypothesis false: no promise", font_size=24, color=GREY).next_to(ok, DOWN, buff=0.2)
        self.play(Write(bad), run_time=1.0)
        self.play(outbox.animate.set_stroke(GREY), out_l.animate.set_color(GREY), run_time=0.65)
        self.wait(d[4] - 1.65)

        self.play(
            outbox.animate.set_stroke(MAROON),
            out_l.animate.set_color(WHITE),
            FadeOut(bad),
            run_time=0.5,
        )
        arrow_note = Text("Q is guaranteed only when P is true", font_size=26).to_edge(DOWN)
        p_lbl = Text("P", font_size=28, color=YELLOW).next_to(ar, UP, buff=0.1)
        q_lbl = Text("Q", font_size=28, color=YELLOW).next_to(ar, DOWN, buff=0.1)
        self.play(Write(arrow_note), Write(p_lbl), Write(q_lbl), run_time=1.4)
        self.wait(d[5] - 0.5 - 1.4)

        self.play(FadeOut(arrow_note), FadeOut(p_lbl), FadeOut(q_lbl), run_time=0.35)
        logic = Text("If P then Q", font_size=40, color=WHITE).shift(UP * 0.2)
        self.play(Write(logic), run_time=1.25)
        self.wait(d[6] - 0.35 - 1.25)

        truth = Text("Never P true with Q false", font_size=28, color=GREEN).to_edge(DOWN)
        self.play(Write(truth), Indicate(ar, color=GREEN), run_time=1.15)
        end = Text("Reliable trigger: right input, promised output", font_size=26, color=BLUE).next_to(truth, UP, buff=0.2)
        self.play(Write(end), run_time=0.95)
        self.wait(max(0.1, d[7] - 1.15 - 0.95 - 0.5 - 0.5))
        self.play(
            FadeOut(VGroup(form, inbox, outbox, in_l, out_l, ar, ok, logic, truth, end)),
            run_time=0.5,
        )
        self.wait(0.5)
