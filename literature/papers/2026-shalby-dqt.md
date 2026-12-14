# DQT: Dynamic Quantization Training via Dequantization-Free Nested Integer Arithmetic

- Citation key: `shalby2026dqt`.
- Authors: Hazem Hesham Yousef Shalby; Fabrizio Pittorino; Francesca Palermo; Diana Trojaniello; Manuel Roveri.
- Publication: AAAI 2026, 40(30), pages 25252–25259; DOI 10.1609/aaai.v40i30.39717.
- Text reviewed: [extended preprint, arXiv:2508.09176v1](https://arxiv.org/html/2508.09176v1).
- Metadata: [publisher record](https://ojs.aaai.org/index.php/AAAI/article/view/39717).
- Reviewed: 2026-12-01; Sections 4–5 and Appendices B–C.

## Mechanism and comparison boundary

Nested integer codes and power-of-two-related scales permit precision changes
through shifts, with compatible integer layer operations. A learned per-input
controller selects layer widths; controller and backbone are trained jointly.
Activation clipping and output-range preparation are part of scale management.

This is genuine input-dependent inference, not merely a configurable static
engine. Cheap integer precision transitions and dynamic layer selection are
already established here. Its nested quantization/shift semantics should not
be substituted for direct ties-to-even rounding of an arbitrary original BF16
activation. Compare the numeric contract, training requirements, decision
granularity and stored representation. Bit-operation counts do not price a
different SRAM, im2col buffer or systolic datapath.

## Retained-code contract refresh — 14 December 2026

Revisited Section 4, Appendix B Equations 23–26 and Appendix C's transition
error discussion/Equation 30 in the linked version 1. No training, hardware
implementation or experiments reproduced.

Appendix B marks replacement of the original normalized source by its master
integer as approximate. Appendix C distinguishes logical floor shifts from
nearest rounding and discusses systematic errors handled through QAT. Thus the
transition is not a promise of fresh source-based nearest-even codes.

Compare separately: exact future-code recovery; preservation of a fixed
source-relative error allowance; and empirical task accuracy after training.
An exact conversion of a retained approximation can satisfy a numerical bound
while producing different codes from fresh quantization. Establishing that
bound requires the actual codebooks, scales, clipping and source coverage;
cheap shifts alone do not prove it or quantify native energy.
