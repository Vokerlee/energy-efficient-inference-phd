# Efficient Winograd Convolution via Integer Arithmetic

- Citation key: `meng2019integerwinograd`.
- Authors: Lingchuan Meng; John Brothers.
- Publication: arXiv:1901.01965v1,2019.
- Primary source: [full text](https://arxiv.org/html/1901.01965v1).
- Reviewed: 2026-12-01. Focus: Sections3.3–4.4: complex construction, filter scaling and evaluation.

## Contribution and comparison boundary

The construction uses complex interpolation points and conjugate reuse
to trade multiplication count against integer width. Its F4 example uses
more real products than rational F4 but smaller filter-width growth.
Arithmetic-count reduction therefore cannot be assessed independently of
operand width and hardware support.

A separate lossy transformed-filter scaling scheme uses small integer
multipliers and shifts, with preparation before inference and reverse
scaling at output reconstruction. Existing quantized-model tests evaluate
its accuracy; this is not current-input activation scale selection.

Compare complex-product realization, extra sums, prepared filters, source
observations and output traffic on the same matrix interface. A generic
integer Winograd or shift-based rescaling claim is already covered. The
paper's width-based efficiency analysis is not measured energy for a
fixed-INT8 systolic or photonic backend. Published results were not
reproduced here.
