# PTX reciprocal, multiplication and packed-conversion semantics

- Citation key: `nvidia2026ptxreciprocal`.
- Author: NVIDIA.
- Source: [PTX ISA manual, reciprocal instructions](https://docs.nvidia.com/cuda/parallel-thread-execution/#floating-point-instructions-rcp).
- Version/access: rendered PTX9.5,2026-12-07.
- **Focused documentation reading:** §1.1 and §9.7.3.13; no implementation reproduced.
- Additional focused reading, 15 December 2026: §§5.2.3, 6.5.2,
  [9.7.3.5 (`mul`)](https://docs.nvidia.com/cuda/parallel-thread-execution/#floating-point-instructions-mul)
  and [9.7.10.24 (`cvt`)](https://docs.nvidia.com/cuda/parallel-thread-execution/#data-movement-and-conversion-instructions-cvt).

## Mechanism and comparison boundary

The manual distinguishes approximate FP32 reciprocal from explicitly rounded
reciprocal operations. The approximate form has a stated maximum error of one
ULP; rounded forms expose nearest-even, toward-zero and directed rounding.
Subnormal handling depends on target and the optional flush-to-zero modifier.

Reciprocal/multiply activation conversion therefore needs an explicit arithmetic
contract. An approximate reciprocal cannot silently replace a rounded one in
bit-level validation. A nearest-even reciprocal followed by a one-ULP decrement
also differs from directly rounding toward zero in some cases.

PTX is a virtual ISA translated to native instructions. This source does not
establish one-cycle reciprocal, its energy, or native support on another matrix
accelerator. Charge range observation, row buffering, scalar reciprocal and
per-value normalization separately from receiving matrix operations.

## Packed conversion and source-code interpretation

Packed E2M1 conversion exposes nearest-even and random-bit-dependent stochastic
forms. These require separate support arguments. Multiplication has explicit
rounding and optional subnormal flushing; optimization can change unqualified
operation sequences. Reading C++ expressions therefore does not establish a
generated kernel's exact arithmetic. No kernel compilation or conformance test
was performed in this review.
