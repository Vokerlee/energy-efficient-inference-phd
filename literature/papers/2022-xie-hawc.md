# Optimizing Half Precision Winograd Convolution on ARM Many-Core Processors

- Citation key: `xie2022hawc`.
- Authors: Dedong Xie; Zhen Jia; Zili Zhang; Xin Jin.
- Publication: APSys 2022, pages 53–60; DOI 10.1145/3546591.3547529.
- Sources: [publisher](https://doi.org/10.1145/3546591.3547529), [author-hosted PDF](https://xinjin.github.io/files/APSys22_HAWC.pdf), [Amazon Science PDF](https://cdn.amazon.science/ca/95/0106e6ab4e2c91ce727f67d52cf8/optimizing-half-precision-winograd-convolution-on-arm-many-core-processors.pdf).
- Reviewed: 2026-12-07. Status: **full-text focused reading**, Sections 3.1–3.5 and 4.1–4.2; performance figures not independently reproduced.

## Mechanism and relevance

HAWC combines FP16 ARM NEON transforms, blocked transformed matrices, reuse of
resident weight blocks and JIT-generated multiply kernels. Transformation writes
place coefficients directly into the blocked multiplication layout. Section 3
charges register/cache limits, result loads/stores and scheduling, rather than
comparing product counts alone.

Use it as a stronger floating software comparator for packing and transform
placement. Prepared kernels and hardware-shaped blocking do not establish an
autonomous activation-range or precision controller.

## Evaluation boundary

Section 4 benchmarks VGG/FusionNet layer shapes. Its accuracy experiment uses
uniform synthetic inputs, Xavier weights and a long-double direct reference;
this is not task-quality validation on generative inference. Its proposed
acceptable-error interpretation is not a transferable network guarantee.
ARM execution speedups do not establish systolic-array cycles or energy, and
FP16 arithmetic is distinct from an INT32 inverse behind an FP32 matrix interface.
