from manim import *
import numpy as np

class IsoscelesBaseAnglesTwoColumnProofScene(Scene):
    def construct(self):
        # Helper for Zone C explanations
        def ztext(msg, color=WHITE):
            t = Text(msg, font_size=24, color=color)
            t.to_edge(DOWN)
            return t

        # Key points from prompt
        A = np.array([-4.8, -2.2, 0])
        B = np.array([0.2, -2.2, 0])
        C = np.array([-2.3, 1.5, 0])
        D = np.array([-2.3, -2.2, 0])

        # Triangle lines
        line_ab = Line(A, B, color=BLUE, stroke_width=5)
        line_ac = Line(A, C, color=BLUE, stroke_width=5)
        line_bc = Line(B, C, color=BLUE, stroke_width=5)
        line_cd = Line(C, D, color=TEAL, stroke_width=4)

        # Points and labels
        dots = VGroup(*[Dot(p, color=WHITE) for p in [A, B, C, D]])
        dot_a, dot_b, dot_c, dot_d = dots
        lab_a = Text("A", font_size=28).next_to(dot_a, DOWN + LEFT, buff=0.18)
        lab_b = Text("B", font_size=28).next_to(dot_b, DOWN + RIGHT, buff=0.18)
        lab_c = Text("C", font_size=28).next_to(dot_c, UP, buff=0.18)
        lab_d = Text("D", font_size=28, color=TEAL).next_to(dot_d, DOWN, buff=0.2)

        # Tick marks on equal sides
        tick1 = Line(np.array([-3.95, -1.25, 0]), np.array([-3.55, -0.95, 0]), color=YELLOW, stroke_width=4)
        tick2 = Line(np.array([-1.05, -0.95, 0]), np.array([-0.65, -1.25, 0]), color=YELLOW, stroke_width=4)

        # Angles
        ang_a_base = Angle(line_ac, line_ab, radius=0.45, color=ORANGE)
        ang_b_base = Angle(Line(B, A), line_bc, radius=0.45, color=ORANGE)
        ang_acd = Angle(Line(C, A), line_cd, radius=0.5, color=GREEN)
        ang_dcb = Angle(line_cd, Line(C, B), radius=0.65, color=GREEN)
        ang_cad = Angle(Line(A, C), Line(A, D), radius=0.42, color=ORANGE)
        ang_dbc = Angle(Line(B, D), Line(B, C), radius=0.42, color=ORANGE)

        # Equal angle marks near C
        mark1 = Line(np.array([-2.55, 0.78, 0]), np.array([-2.05, 0.78, 0]), color=GREEN, stroke_width=3)
        mark2 = Line(np.array([-2.55, 0.48, 0]), np.array([-2.05, 0.48, 0]), color=GREEN, stroke_width=3)

        # Act 1 title block in Zone A, kept clear of apex
        title = Text("Base Angles of an\nIsosceles Triangle", font_size=40, color=GOLD)
        title.move_to(np.array([0, 3.45, 0]))
        subtitle = Text("Two-Column Proof", font_size=26, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.15)

        # Left callouts, safely left of triangle
        box1 = RoundedRectangle(width=2.5, height=1.1, corner_radius=0.12, color=WHITE, fill_opacity=0.08)
        box1.move_to(np.array([-5.0, 0.2, 0]))
        txt1 = Text("AC = BC", font_size=30, color=YELLOW).move_to(box1.get_center())
        box2 = RoundedRectangle(width=3.2, height=1.1, corner_radius=0.12, color=WHITE, fill_opacity=0.08)
        box2.move_to(np.array([-5.0, -1.2, 0]))
        txt2 = Text("Prove ∠A = ∠B", font_size=28, color=ORANGE).move_to(box2.get_center())

        exp = ztext("AC and BC are equal sides.")

        # ACT 1
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(subtitle, shift=DOWN * 0.2))
        self.wait(1)
        self.play(Create(line_ab))
        self.wait(1)
        self.play(Create(line_ac), Create(line_bc))
        self.wait(1)
        self.play(FadeIn(dot_a), FadeIn(dot_b), FadeIn(dot_c), Write(lab_a), Write(lab_b), Write(lab_c))
        self.wait(1)
        self.play(Create(tick1), Create(tick2), FadeIn(box1), Write(txt1))
        self.wait(1)
        self.play(Create(ang_a_base), Create(ang_b_base), FadeIn(box2), Write(txt2), Write(exp))
        self.wait(3)

        # ACT 2
        self.play(FadeOut(title), FadeOut(subtitle), FadeOut(exp))
        exp = ztext("Draw CD so it bisects angle C.")
        caption_box = RoundedRectangle(width=4.2, height=1.0, corner_radius=0.12, color=WHITE, fill_opacity=0.08)
        caption_box.move_to(np.array([-4.6, -3.0, 0]))
        caption = Text("Construct CD to bisect ∠C", font_size=24, color=TEAL).move_to(caption_box.get_center())
        self.play(FadeIn(dot_d), Write(lab_d))
        self.wait(1)
        self.play(Create(line_cd))
        self.wait(1)
        self.play(Create(ang_acd), Create(ang_dcb), FadeIn(mark1), FadeIn(mark2))
        self.wait(1)
        self.play(FadeIn(caption_box), Write(caption), Write(exp))
        self.wait(3)

        # Diagram group for left side
        diagram = VGroup(
            line_ab, line_ac, line_bc, line_cd,
            dot_a, dot_b, dot_c, dot_d,
            lab_a, lab_b, lab_c, lab_d,
            tick1, tick2,
            ang_a_base, ang_b_base, ang_acd, ang_dcb,
            mark1, mark2,
            box1, txt1, box2, txt2, caption_box, caption
        )

        # ACT 3 proof table
        self.play(FadeOut(exp))
        exp = ztext("Let's organize the proof clearly.")
        self.play(diagram.animate.scale(0.95).move_to(np.array([-3.0, -0.5, 0])))
        self.wait(1)

        frame = RoundedRectangle(width=5.9, height=5.2, corner_radius=0.1, color=WHITE, fill_opacity=0.04)
        frame.move_to(np.array([3.35, -0.35, 0]))
        vline = Line(np.array([3.35, 2.55, 0]), np.array([3.35, -2.95, 0]), color=WHITE, stroke_width=2)
        htop = Line(np.array([1.75, 2.1, 0]), np.array([5.0, 2.1, 0]), color=WHITE, stroke_width=2)
        row_y = [1.35, 0.55, -0.25, -1.05, -1.85]
        row_lines = VGroup(*[Line(np.array([1.75, y, 0]), np.array([5.0, y, 0]), color=GRAY, stroke_width=1) for y in row_y])
        st_head = Text("Statements", font_size=28, color=WHITE).move_to(np.array([2.45, 2.45, 0]))
        rs_head = Text("Reasons", font_size=28, color=WHITE).move_to(np.array([4.25, 2.45, 0]))

        left_x = 1.88
        right_x = 3.48
        ys = [1.72, 0.92, 0.12, -0.68, -1.48, -2.28]
        stmts = [
            Text("1. AC = BC", font_size=24, color=YELLOW),
            Text("2. ∠ACD = ∠DCB", font_size=24, color=GREEN),
            Text("3. CD = CD", font_size=24, color=TEAL),
            Text("4. △ACD ≅ △BCD", font_size=23, color=WHITE),
            Text("5. ∠CAD = ∠DBC", font_size=23, color=ORANGE),
            Text("6. ∠A = ∠B", font_size=24, color=ORANGE),
        ]
        reasons = [
            Text("Given", font_size=24, color=WHITE),
            Text("CD bisects ∠C", font_size=24, color=WHITE),
            Text("Reflexive property", font_size=24, color=WHITE),
            Text("SAS", font_size=24, color=WHITE),
            Text("CPCTC", font_size=24, color=WHITE),
            Text("D lies on AB, so\n∠A = ∠CAD and\n∠B = ∠DBC", font_size=19, color=WHITE),
        ]
        for obj, y in zip(stmts, ys):
            obj.move_to(np.array([2.55, y, 0])).align_to(np.array([left_x, y, 0]), LEFT)
        for obj, y in zip(reasons, ys):
            obj.move_to(np.array([4.18, y, 0])).align_to(np.array([right_x, y, 0]), LEFT)

        self.play(Create(frame), Create(vline), Create(htop), Write(st_head), Write(rs_head))
        self.wait(1)
        self.play(Create(row_lines), Write(exp))
        self.wait(1)
        for i in range(3):
            self.play(Write(stmts[i]), Write(reasons[i]))
            self.wait(1)
        self.play(Indicate(tick1), Indicate(tick2), Indicate(ang_acd), Indicate(ang_dcb), Indicate(line_cd))
        self.wait(3)

        # ACT 4 congruence
        self.play(FadeOut(exp))
        exp = ztext("Now use SAS, then match angles.")
        tri_acd = Polygon(diagram[4].get_center(), diagram[9].get_center(), diagram[6].get_center(), color=BLUE, fill_color=BLUE, fill_opacity=0.14, stroke_width=0)
        tri_bcd = Polygon(diagram[5].get_center(), diagram[9].get_center(), diagram[6].get_center(), color=PURPLE, fill_color=PURPLE, fill_opacity=0.14, stroke_width=0)
        self.play(FadeIn(tri_acd), FadeIn(tri_bcd), Write(exp))
        self.wait(1)
        self.play(Write(stmts[3]), Write(reasons[3]))
        self.wait(1)
        self.play(Indicate(stmts[0]), Indicate(stmts[1]), Indicate(stmts[2]))
        self.wait(2)
        self.play(Create(ang_cad), Create(ang_dbc))
        self.wait(1)
        self.play(Write(stmts[4]), Write(reasons[4]))
        self.wait(3)

        # ACT 5 conclusion
        self.play(FadeOut(exp))
        exp = ztext("So the base angles are equal.")
        theorem_box = RoundedRectangle(width=6.6, height=1.15, corner_radius=0.14, color=ORANGE, fill_opacity=0.08)
        theorem_box.move_to(np.array([0.2, -3.0, 0]))
        theorem = Text("Therefore, ∠A = ∠B", font_size=34, color=ORANGE).move_to(theorem_box.get_center())

        self.play(Write(stmts[5]), Write(reasons[5]), Write(exp))
        self.wait(1)
        self.play(Indicate(ang_cad), Indicate(ang_dbc))
        self.wait(1)
        self.play(FadeIn(theorem_box), Write(theorem))
        self.wait(1)
        self.play(ang_a_base.animate.set_color(ORANGE), ang_b_base.animate.set_color(ORANGE))
        self.wait(3)

        # Clean final layout: keep diagram and proof, remove clutter
        self.play(
            FadeOut(box1), FadeOut(txt1), FadeOut(box2), FadeOut(txt2),
            FadeOut(caption_box), FadeOut(caption), FadeOut(mark1), FadeOut(mark2),
            FadeOut(tri_acd), FadeOut(tri_bcd), FadeOut(ang_acd), FadeOut(ang_dcb),
            FadeOut(ang_cad), FadeOut(ang_dbc), FadeOut(exp)
        )
        takeaway = Text("Key Takeaway:", font_size=32, color=GOLD)
        takeaway.move_to(np.array([0, 3.35, 0]))
        summary = Text("In an isosceles triangle, equal sides\nlead to equal base angles.", font_size=24, color=WHITE)
        summary.move_to(np.array([0.6, 2.55, 0]))
        self.play(Write(takeaway), Write(summary))
        self.wait(5)