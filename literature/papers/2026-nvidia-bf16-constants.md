# NVIDIA CUDA: BF16 finite boundaries and special encodings

- Citation key: `nvidia2026bf16constants`.
- Organization: NVIDIA.
- Type: official format/API reference, CUDA Math API 13.5; not a research paper.
- Primary: [archived BF16 arithmetic constants](https://docs.nvidia.com/cuda/archive/13.5.0/cuda-math-api/cuda_math_api/group__CUDA__MATH__INTRINSIC__BFLOAT16__CONSTANTS.html).
- Reviewed: 2026-12-14, Section 5.1.1 only. No native instruction was executed.

## Verified format facts

The reference distinguishes maximum finite BF16 `0x7f7f`, positive infinity
`0x7f80`, minimum denormal `0x0001`, and negative zero `0x8000`. These boundaries
must be distinguished when producing actual operand words. A conversion that
uses the infinity encoding as its maximum finite endpoint is incorrect.

## Relevance and limits

The documented constants anchor finite-range and subnormal boundary checks for
exact software reference models. They do not prove that a particular device
preserves subnormals during matrix arithmetic, or establish its rounding and
accumulation semantics. A representation-error argument must state those
separate execution assumptions explicitly. Saturating a reconstruction to a
range known to contain its original source is also a different operation from
saturating an interval bound that must enclose unknown values; the latter can
invalidate interval correctness. This distinction is mathematical analysis,
not a claim made by the CUDA constants page.
