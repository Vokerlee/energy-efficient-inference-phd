# Towards Efficient and Accurate Winograd Convolution via Full Quantization

- Citation key: `chen2023paw`.
- Authors: Tianqi Chen; Weixiang Xu; Weihan Chen; Peisong Wang; Jian Cheng.
- Source: [primary source](https://papers.nips.cc/paper_files/paper/2023/hash/400a2e6a82520b690810b97fd67fcc4e-Abstract-Conference.html).
- Publication: NeurIPS2023.
- Full text: [proceedings PDF](https://www.proceedings.com/content/075/075280-0885open.pdf).
- Reviewed: 2026-11-30. Status: **full-text focused reading**.
- Reading focus: §§3–4.2.3, equations13–29, and §5.1 experimental preparation.

## Findings and relevance

PAW fits the input, weight and output transformation matrices jointly against
floating-point convolution outputs using calibration inputs and a
straight-through gradient approximation. This is offline post-training
optimization, not live selection of layer precision.

FSQ represents the scales of the accumulated Winograd-domain output as an
outer product of row and column vectors. These factors move into the two
inverse-transform matrices; their quantization and intermediate requantization
enable fully quantized execution. The factors are fitted by alternating
least-squares updates and rounding over collected samples. The preparation
uses1024 unlabeled images and20k optimization iterations in §5.1.

The factorization argument assumes zero-mean independent input/weight variables
and a Gaussian approximation after channel accumulation. It is not an exact
statement about arbitrary observed activation ranges.

## Limits

Integer transforms, transformed-domain scale balancing and full quantization
are prior art. The focused sections do not demonstrate an autonomous live
range/bitwidth controller or a reusable producer-grid storage schedule.
Prepared general transform coefficients are not automatically a fixed shift/add
graph. Hardware traffic and end-to-end generation quality require separate
evaluation. No reported result was reproduced.
