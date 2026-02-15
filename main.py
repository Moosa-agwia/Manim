from manim import *

class LogicGatesLevel1(MovingCameraScene):
    def construct(self):
        title = Text("Logic Gates & Boolean Algebra", font_size=64, color=BLUE)
        self.play(self.camera.frame.animate.scale(1.2))
        self.play(Write(title))
        self.wait(2)
        self.play(FadeOut(title))

        not_title = Text("NOT Gate", font_size=48, color=GREEN).to_edge(UP)
        self.play(Write(not_title))
        triangle = Polygon(LEFT*2 + DOWN, LEFT*2 + UP, RIGHT*1, color=WHITE)
        circle = Circle(radius=0.2).next_to(triangle, RIGHT, buff=0)
        input_line = Line(LEFT*4, LEFT*2)
        output_line = Line(circle.get_right(), RIGHT*4)
        not_gate = VGroup(triangle, circle, input_line, output_line)
        self.play(Create(not_gate))
        self.wait(1)
        not_boolean = MathTex(r"\overline{A}", font_size=48).next_to(not_gate, DOWN)
        not_text = Text("Boolean Expression", font_size=24).next_to(not_boolean, DOWN)
        self.play(Write(not_boolean))
        self.play(FadeIn(not_text))
        self.wait(2)
        self.play(FadeOut(VGroup(not_gate, not_boolean, not_text, not_title)))

        and_title = Text("AND Gate", font_size=48, color=BLUE).to_edge(UP)
        self.play(Write(and_title))
        rect = Rectangle(height=2, width=2)
        arc = Arc(radius=1, start_angle=-PI/2, angle=PI).shift(RIGHT)
        input1 = Line(LEFT*4, LEFT*2 + UP*0.5)
        input2 = Line(LEFT*4, LEFT*2 + DOWN*0.5)
        output = Line(RIGHT*3, RIGHT*4)
        and_gate = VGroup(rect, arc, input1, input2, output)
        self.play(Create(and_gate))
        self.wait(1)
        and_boolean = MathTex("A \\cdot B", font_size=48).next_to(and_gate, DOWN)
        self.play(Write(and_boolean))
        self.wait(2)
        self.play(FadeOut(VGroup(and_gate, and_boolean, and_title)))

        or_title = Text("OR Gate", font_size=48, color=YELLOW).to_edge(UP)
        self.play(Write(or_title))
        left_arc = Arc(radius=2, start_angle=-PI/2, angle=PI)
        right_arc = Arc(radius=2, start_angle=-PI/2, angle=PI).shift(RIGHT)
        back_arc = Arc(radius=2.2, start_angle=-PI/2, angle=PI).shift(LEFT*0.7)
        in1 = Line(LEFT*4, LEFT*2 + UP*0.5)
        in2 = Line(LEFT*4, LEFT*2 + DOWN*0.5)
        out = Line(RIGHT*3, RIGHT*4)
        or_gate = VGroup(left_arc, right_arc, back_arc, in1, in2, out)
        self.play(Create(or_gate))
        self.wait(1)
        or_boolean = MathTex("A + B", font_size=48).next_to(or_gate, DOWN)
        self.play(Write(or_boolean))
        self.wait(2)
        self.play(FadeOut(VGroup(or_gate, or_boolean, or_title)))

        final = Text("NAND and NOR = Universal Gates", font_size=52, color=GOLD)
        explain = Text("All digital circuits are built from them", font_size=28).next_to(final, DOWN)
        self.play(Write(final))
        self.play(FadeIn(explain))
        self.wait(3)
        end = Text("Foundation of Computer Engineering", font_size=48, color=GREEN)
        self.play(FadeOut(final), FadeOut(explain))
        self.play(Write(end))
        self.wait(3)

class DigitalLogicLevel2(MovingCameraScene):
    def construct(self):
        title = Text("Digital Logic – Level 2", font_size=64, color=BLUE)
        subtitle = Text("Boolean Algebra & Circuit Construction", font_size=32, color=YELLOW).next_to(title, DOWN)
        self.play(Write(title))
        self.play(FadeIn(subtitle, shift=UP))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))
        ba_title = Text("Boolean Algebra", font_size=56, color=GREEN)
        self.play(Write(ba_title))
        laws = VGroup(
            MathTex("A + 0 = A"),
            MathTex("A \\cdot 1 = A"),
            MathTex("A + \\overline{A} = 1"),
            MathTex("A \\cdot \\overline{A} = 0")
        ).arrange(DOWN).next_to(ba_title, DOWN)
        self.play(FadeIn(laws, shift=RIGHT))
        self.wait(3)
        self.play(FadeOut(ba_title), FadeOut(laws))
        dm_title = Text("De Morgan’s Laws", font_size=56, color=RED)
        self.play(Write(dm_title))
        dm_laws = VGroup(
            MathTex("\\overline{A \\cdot B} = \\overline{A} + \\overline{B}"),
            MathTex("\\overline{A + B} = \\overline{A} \\cdot \\overline{B}")
        ).arrange(DOWN).next_to(dm_title, DOWN)
        self.play(FadeIn(dm_laws, shift=UP))
        self.wait(3)
        self.play(FadeOut(dm_title), FadeOut(dm_laws))
        nor_title = Text("Building Logic Using ONLY NOR", font_size=56, color=GOLD)
        self.play(Write(nor_title))
        constructions = VGroup(
            MathTex("\\text{NOT } A = A \\downarrow A"),
            MathTex("A + B = \\overline{(A \\downarrow B)}"),
            MathTex("A \\cdot B = (A \\downarrow A) \\downarrow (B \\downarrow B)")
        ).arrange(DOWN).next_to(nor_title, DOWN)
        self.play(FadeIn(constructions, shift=RIGHT))
        self.wait(4)
        self.play(FadeOut(nor_title), FadeOut(constructions))
        ha_title = Text("Half Adder", font_size=56, color=BLUE)
        self.play(Write(ha_title))
        ha_desc = Text("Adds two single bits", font_size=28).next_to(ha_title, DOWN)
        self.play(FadeIn(ha_desc))
        ha_eq = VGroup(
            MathTex("Sum = A \\oplus B"),
            MathTex("Carry = A \\cdot B")
        ).arrange(DOWN).next_to(ha_desc, DOWN)
        self.play(FadeIn(ha_eq, shift=UP))
        self.wait(3)
        self.play(FadeOut(ha_title), FadeOut(ha_desc), FadeOut(ha_eq))
        real = Text("Real CPUs are built from these blocks", font_size=48, color=GREEN)
        chips = Text("Adders • Registers • ALU", font_size=32).next_to(real, DOWN)
        self.play(Write(real))
        self.play(FadeIn(chips))
        self.wait(3)
        self.play(FadeOut(real), FadeOut(chips))
        end = Text("You are now ready for Digital Design", font_size=56, color=BLUE)
        self.play(Write(end))
        self.wait(3)

# ===== نفس النمط لـ Levels 3, 4, 5 =====
class DigitalLogicLevel3(MovingCameraScene):
    def construct(self):
        title = Text("Digital Logic – Level 3", font_size=64, color=BLUE)
        subtitle = Text("Full Adders, K-Maps & ALU Basics", font_size=32, color=YELLOW).next_to(title, DOWN)
        self.play(Write(title))
        self.play(FadeIn(subtitle, shift=UP))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))
        fa_title = Text("Full Adder", font_size=56, color=GREEN)
        self.play(Write(fa_title))
        fa_eq = VGroup(
            MathTex("Sum = A \\oplus B \\oplus C_{in}"),
            MathTex("Carry = (A \\cdot B) + (B \\cdot C_{in}) + (A \\cdot C_{in})")
        ).arrange(DOWN).next_to(fa_title, DOWN)
        self.play(FadeIn(fa_eq, shift=RIGHT))
        self.wait(4)
        self.play(FadeOut(VGroup(fa_title, fa_eq)))
        rca_title = Text("4-bit Ripple Carry Adder", font_size=56, color=BLUE)
        self.play(Write(rca_title))
        rca_desc = Text("Chain 4 Full Adders → Add 4-bit numbers", font_size=28).next_to(rca_title, DOWN)
        self.play(FadeIn(rca_desc))
        self.wait(3)
        self.play(FadeOut(rca_title), FadeOut(rca_desc))
        kmap_title = Text("Karnaugh Map (K-Map)", font_size=56, color=RED)
        self.play(Write(kmap_title))
        kmap_example = VGroup(
            Text("Simplify Boolean Expressions visually", font_size=28),
            MathTex("F(A,B,C,D) = \\sum m(0,1,2,5,7,8,9,10,14)")
        ).arrange(DOWN).next_to(kmap_title, DOWN)
        self.play(FadeIn(kmap_example))
        self.wait(3)
        self.play(FadeOut(VGroup(kmap_title, kmap_example)))
        simpl_title = Text("Logic Simplification", font_size=56, color=ORANGE)
        self.play(Write(simpl_title))
        simpl_eq = VGroup(
            MathTex("F(A,B,C) = A\\cdot B + A\\cdot \\overline{B} + \\overline{A}\\cdot B"),
            MathTex("Simplified: F(A,B,C) = A + B")
        ).arrange(DOWN).next_to(simpl_title, DOWN)
        self.play(FadeIn(simpl_eq))
        self.wait(3)
        self.play(FadeOut(VGroup(simpl_title, simpl_eq)))
        alu_title = Text("ALU Basics", font_size=56, color=PURPLE)
        self.play(Write(alu_title))
        alu_desc = Text("Arithmetic & Logic Unit performs operations inside CPU", font_size=28).next_to(alu_title, DOWN)
        alu_ops = VGroup(
            Text("ADD / SUBTRACT"),
            Text("AND / OR / NOT / XOR"),
            Text("SHIFT LEFT / SHIFT RIGHT")
        ).arrange(DOWN).next_to(alu_desc, DOWN)
        self.play(FadeIn(alu_desc))
        self.play(FadeIn(alu_ops))
        self.wait(4)
        self.play(FadeOut(VGroup(alu_title, alu_desc, alu_ops)))
        end = Text("You are now ready for Digital Design Level 3", font_size=56, color=GREEN)
        self.play(Write(end))
        self.wait(3)

# Level 4
class DigitalLogicLevel4(MovingCameraScene):
    def construct(self):
        title = Text("Digital Logic – Level 4", font_size=64, color=BLUE)
        subtitle = Text("Flip-Flops, Registers, ALU & CPU Control", font_size=32, color=YELLOW).next_to(title, DOWN)
        self.play(Write(title))
        self.play(FadeIn(subtitle, shift=UP))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))
        ff_title = Text("Flip-Flops", font_size=56, color=GREEN)
        self.play(Write(ff_title))
        ff_list = VGroup(
            Text("SR Flip-Flop: Set / Reset"),
            Text("D Flip-Flop: Data Latch"),
            Text("JK Flip-Flop: Toggle Function"),
            Text("T Flip-Flop: Single-bit Counter")
        ).arrange(DOWN).next_to(ff_title, DOWN)
        self.play(FadeIn(ff_list))
        self.wait(3)
        self.play(FadeOut(VGroup(ff_title, ff_list)))
        reg_title = Text("Registers & Counters", font_size=56, color=ORANGE)
        self.play(Write(reg_title))
        reg_desc = Text("Registers store multiple bits; Counters keep track of sequences", font_size=28).next_to(reg_title, DOWN)
        self.play(FadeIn(reg_desc))
        self.wait(3)
        self.play(FadeOut(reg_title), FadeOut(reg_desc))
        mux_title = Text("Multiplexers / Demultiplexers", font_size=56, color=RED)
        self.play(Write(mux_title))
        mux_desc = VGroup(
            Text("Multiplexer: selects 1 input from many"),
            Text("Demultiplexer: routes input to 1 output")
        ).arrange(DOWN).next_to(mux_title, DOWN)
        self.play(FadeIn(mux_desc))
        self.wait(3)
        self.play(FadeOut(VGroup(mux_title, mux_desc)))
        alu_title = Text("Multi-bit ALU", font_size=56, color=PURPLE)
        self.play(Write(alu_title))
        alu_ops = VGroup(
            Text("ADD / SUB / AND / OR / XOR / SHIFT"),
            Text("Handles multiple bits in parallel"),
        ).arrange(DOWN).next_to(alu_title, DOWN)
        self.play(FadeIn(alu_ops))
        self.wait(3)
        self.play(FadeOut(VGroup(alu_title, alu_ops)))
        cpu_title = Text("CPU Control Signals", font_size=56, color=TEAL)
        self.play(Write(cpu_title))
        cpu_desc = VGroup(
            Text("Controls which operation ALU executes"),
            Text("Manages data flow between Registers & Memory")
        ).arrange(DOWN).next_to(cpu_title, DOWN)
        self.play(FadeIn(cpu_desc))
        self.wait(3)
        flow_title = Text("Simple Microprogram / Execution Flow", font_size=56, color=GOLD)
        self.play(Write(flow_title))
        flow_desc = Text("Instruction fetched → Decoded → Executed → Result stored", font_size=28).next_to(flow_title, DOWN)
        self.play(FadeIn(flow_desc))
        self.wait(3)
        self.play(FadeOut(flow_title), FadeOut(flow_desc))
        end = Text("You are now ready for Advanced Digital Design", font_size=56, color=GREEN)
        self.play(Write(end))
        self.wait(4)

# Level 5
class DigitalLogicLevel5CPU(MovingCameraScene):
    def construct(self):
        title = Text("Digital Logic – Level 5", font_size=64, color=BLUE)
        subtitle = Text("Full CPU Simulation with ALU, Registers & Control", font_size=32, color=YELLOW).next_to(title, DOWN)
        self.play(Write(title))
        self.play(FadeIn(subtitle, shift=UP))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))
        cpu_title = Text("CPU Architecture Overview", font_size=56, color=GREEN)
        self.play(Write(cpu_title))
        cpu_blocks = VGroup(
            Rectangle(width=3, height=1.5, color=BLUE).shift(UP*2).set_fill(BLUE, 0.3),
            Rectangle(width=3, height=1.5, color=ORANGE).shift(DOWN*2).set_fill(ORANGE,0.3),
            Rectangle(width=3, height=1.5, color=RED).shift(RIGHT*4)
        )
        labels = VGroup(
            Text("Control Unit").move_to(cpu_blocks[0].get_center()),
            Text("Registers / Memory").move_to(cpu_blocks[1].get_center()),
            Text("ALU").move_to(cpu_blocks[2].get_center())
        )
        self.play(*[Create(block) for block in cpu_blocks])
        self.play(*[Write(label) for label in labels])
        self.wait(2)
        self.play(FadeOut(VGroup(cpu_title, cpu_blocks, labels)))
        reg_title = Text("Registers & Memory", font_size=56, color=ORANGE)
        self.play(Write(reg_title))
        mem_rects = VGroup(*[Rectangle(width=1.5, height=0.8, color=YELLOW).shift(LEFT*i*1.8) for i in range(4)])
        mem_labels = VGroup(*[Text(f"R{i}").move_to(mem_rects[i].get_center()) for i in range(4)])
        self.play(*[Create(r) for r in mem_rects])
        self.play(*[Write(l) for l in mem_labels])
        self.wait(2)
        self.play(FadeOut(VGroup(reg_title, mem_rects, mem_labels)))
        alu_title = Text("ALU Operations", font_size=56, color=PURPLE)
        self.play(Write(alu_title))
        alu_ops = VGroup(
            Text("ADD / SUB / AND / OR / XOR / SHIFT"),
            Text("Handles multi-bit numbers in parallel"),
        ).arrange(DOWN).next_to(alu_title, DOWN)
        self.play(FadeIn(alu_ops))
        self.wait(3)
        self.play(FadeOut(VGroup(alu_title, alu_ops)))
        cu_title = Text("Control Unit", font_size=56, color=TEAL)
        self.play(Write(cu_title))
        cu_desc = Text("Fetch → Decode → Execute → Store", font_size=32).next_to(cu_title, DOWN)
        self.play(FadeIn(cu_desc))
        self.wait(3)
        self.play(FadeOut(VGroup(cu_title, cu_desc)))
        cycle_title = Text("Instruction Cycle Simulation", font_size=56, color=GOLD)
        self.play(Write(cycle_title))
        steps = VGroup(
            Text("1️⃣ Fetch instruction from memory"),
            Text("2️⃣ Decode instruction in Control Unit"),
            Text("3️⃣ Execute operation in ALU"),
            Text("4️⃣ Store result in Register / Memory")
        ).arrange(DOWN).next_to(cycle_title, DOWN)
        self.play(FadeIn(steps))
        self.wait(4)
        self.play(FadeOut(VGroup(cycle_title, steps)))
        flags_title = Text("Flags & Status Register", font_size=56, color=