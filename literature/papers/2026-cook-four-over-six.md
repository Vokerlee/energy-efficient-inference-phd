# Four Over Six: More Accurate NVFP4 Quantization with Adaptive Block Scaling

- Jack Cook et al.; arXiv:2512.02010v5, revised 9 May 2026; first submitted in December 2025.
- Citation key: `cook2026fouroversix`.
- [Primary version inspected](https://arxiv.org/pdf/2512.02010v5).
- Focused reading, 15 December 2026: Section 3, Table 2 and Section 3.2. Model experiments and kernel code not reproduced.

## Relevant scope

The method evaluates block scales targeting 4 or 6. The paper includes an
online CUDA implementation using packed conversion instructions and register
resident candidates, reporting under 15% overhead for its NVFP4 quantization
kernel. Tensor-scale handling is also changed to keep both choices available.

This is a strong online implementation baseline. Its timing does not measure
another accelerator's energy; budget admission and selecting the MSE winner
are different objectives.

## Pinned implementation reading

Read-only inspection on 15 December 2026 used
[repository commit dadfad6901](https://github.com/mit-han-lab/fouroversix/tree/dadfad6901d473a734fe71e0b082e70ee993e23a).
Focused CUDA `utils.h` error/conversion passages and the Triton
`compute_error_and_select_kernel`: both maintain separate candidate errors.
The CUDA reconstruction includes a tensor-wide factor in float arithmetic.
Input BF16 therefore does not alone fix the precision of the reconstructed
values. No build, execution or generated-code audit was performed; this
snapshot predates the inspected paper revision.

A follow-up source reading examined `utils.h` lines 342–422 and 470–520,
and `fp4_quant_kernel.h` lines 35–80, 165–228 and 400–445 at the same commit.
The nearest branch uses `cvt.rn.satfinite.e2m1x2.f32`; another branch uses
`cvt.rs.satfinite.e2m1x4.f32`. They need separate rounding analyses. The
normalization path forms an inverse block scale, while the decoded-value
expression combines the code, block header and global tensor maximum with
float operations. Optional two-dimensional error reductions also change the
selection cohort. Neither a one-dimensional block size nor ideal single-scale
arithmetic can be assumed for every path. This remains a source-only reading,
without checking compiler output or reproducing measured performance.
