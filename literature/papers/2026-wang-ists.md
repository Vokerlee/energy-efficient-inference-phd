# A Differential Computing Accelerator for LLM Inference Leveraging Bit-Slice Transition Sparsity

- Citation key: `wang2026ists`.
- Authors: Yifan Wang; Zetao Guo; You Xiao; Wendi Sun; Song Chen.
- Version: arXiv2611.34630v1,25 November2026.
- Source: [primary full text](https://arxiv.org/html/2611.34630v1).
- Reviewed:2026-12-06. **Full-text focused reading**, SectionsIII–IV, especially IV-D. Results not reproduced.

## Mechanism and comparison boundary

Reuses bit-slice partial sums through representative patterns and bounded
add/sub corrections. SATC prepares references; FlipPrune deliberately edits bits.
Hardware matches live K/V against references constructed from calibration and
encodes the residual flips, retaining direct fallback.

Online matching and near-pattern reuse are therefore established hardware
mechanisms. Distinguish reference preparation from runtime matching and bit
editing from exact reconstruction. A calibration-free cache populated from
current observations would require separate evidence; the reuse identity itself
is not new. Matching, fallback, buffers and numerical scope remain explicit costs.
