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
