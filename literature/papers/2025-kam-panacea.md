# Panacea: Novel DNN Accelerator using Accuracy-Preserving Asymmetric Quantization and Energy-Saving Bit-Slice Sparsity

- Citation key: `kam2025panacea`.
- Authors: Kam, Dongyun; Yun, Myeongji; Yoo, Sunwoo; Hong, Seungwoo; Zhang, Zhengya; Lee, Youngjoo.
- Publication: HPCA, 2025.
- Source: [paper](https://arxiv.org/abs/2412.10059v1); [full text reviewed](https://arxiv.org/pdf/2412.10059v1).
- Reviewed: 2026-11-08. Status: **full-text focused reading**.
- Reading focus: Asymmetric codes, frequent slices, compensation, and tiled dataflow.
- Evidence: Algorithm/accelerator evaluation.

## What it establishes

Exploits frequent bit slices under asymmetric quantization using specialized compression and compensation rather than only skipping zero slices.

## Relevance to our goals

Shows that representation choice and exploitable bit structure must be co-designed.

## Limits and transfer conditions

Calibrated representation transformations and specialized hardware are not a free autonomous activation policy. Zero-point and compensation costs must remain explicit.

## Mechanism refresh — 2026-12-07

Rechecked primary Sections III-A–III-D, Figures6/8–12 and Eq.(7), plus
[author slides20–23](https://dongyunkam.org/files/HPCA25_slides.pdf).

AQS-GEMM skips frequent nonzero high-order slices with compensation; its
hardware separates sparse and dense outer-product services. This already
covers the general idea of exploiting a shifted code distribution rather
than only zero-valued activations. A new endpoint/center recoding is not
automatically a new architecture or quantization algorithm.

SectionIII-A obtains activation scales/zero points during PTQ calibration.
SectionIII-C adjusts the zero point and determines distribution-based slicing
types from calibration histograms/standard deviations. At inference, those
types select slicing rules and actual slice patterns drive compression/work.
Do not conflate dynamic workload handling with a freshly fitted current-row
precision/representation decision; equally, do not call the whole accelerator
static. DBS preserves four-bit physical slices by dropping some low bits when
the logical LOW portion is wider: it is not universally lossless recoding.

Transfer the frequent-slice and paid-compensation baseline. Test any proposed
current-block selector against that baseline, including retained source data,
counter/formatter passes, SUMW service and local-error changes. No Panacea
implementation, PPA or neural result is reproduced here.
