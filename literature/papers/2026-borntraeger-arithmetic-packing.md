# Arithmetic Packing on Wide Integer Datapaths in DSP Primitives of Modern FPGA Devices

- Citation key: `borntraeger2026arithmeticpacking`.
- Authors: Titus Bornträger; Shane Fleming; Philipp Holzinger; Dietmar Fey; Michaela Blott; Thomas B. Preußer.
- Version: arXiv:2606.11065v1, 9 June 2026.
- Source: [primary text](https://arxiv.org/html/2606.11065v1).
- Reviewed: 2026-12-09. **Focused full-text reading**: Sections III.A–III.E and evaluation setup; synthesis and RTL not reproduced.

## Mechanism and comparison boundary

Uses a DSP pre-adder to pack signed operands. Single-input packing tracks
inter-lane spill with modulo-four reference arithmetic; its lane-width
condition includes continued accumulation. Two-input packing exploits
convolution structure, guard offsets and high/low accumulation handling.
FINN integration includes a buffered/reordering input generator.

Thus arithmetic packing, carry correction and convolution-specific operand
sharing are explicit prior implementations. They do not automatically provide
extra independent outputs through a fixed FP32 array port. Distinguish shared
operands from arbitrary independent matrix products, and price external state,
input generation and output extraction. The inspected design does not establish
an autonomous activation precision/quality policy. Reported FPGA results do
not determine another array's cycle rate or energy.
