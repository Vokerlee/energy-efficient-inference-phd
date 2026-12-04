# Carry-Propagation-Adder-Factored Gemmini Systolic Array for Machine Learning Acceleration

- Citation key: `inayat2021cpafactored`.
- Authors: Kashif Inayat; Jaeyong Chung.
- Publication: Electronics10(6):652,2021.
- Source: [primary record/text](https://www.mdpi.com/2079-9292/10/6/652).
- Reviewed:2026-12-04; focused access scope below.

## Mechanism and comparison boundary

Focused primary reading: Sections3.1–3.3 and the implementation discussion. The design replaces repeated carry-propagating accumulation with carry-save state and factors the final adder/rounding toward column outputs. The paper explicitly accounts for two stored vectors and doubled output-migration registers, plus control forwarding for moved rounding logic.

This is a hardware anatomy comparator: reducing arithmetic logic can increase state and movement. Model accumulator representation, register reads/writes, forwarding, output conversion and control together. Do not equate fewer adders with lower whole-device energy. Its Gemmini dataflow, arithmetic and synthesis scope differ from another accelerator; the inspected description is not proof of our FP32 simulator equivalence or a runtime precision-selection algorithm. The source also prevents treating extraction of shared arithmetic from every PE as a new generic idea.
