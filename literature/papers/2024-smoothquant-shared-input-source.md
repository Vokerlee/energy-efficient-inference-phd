# SmoothQuant implementation: common smoothing across shared-input projections

- Citation key: `smoothquant2024sharedinputsource`.
- Author: SmoothQuant contributors, MIT HAN Lab.
- Type: implementation source, revision `c61476d728e42ae0d8a35e7e78494edcac3237b5`, committed 12 July 2024.
- Source: [pinned smoothing implementation](https://github.com/mit-han-lab/smoothquant/blob/c61476d728e42ae0d8a35e7e78494edcac3237b5/smoothquant/smooth.py).
- Reviewed: 2026-12-11. **Focused source reading**: `smooth_ln_fcs`, `smooth_ln_fcs_llama_like` and their QKV, parallel-attention and gated-FFN call sites in `smooth_lm`. Not executed; this is a source review, not a new full-paper review.

## Mechanism and comparison boundary

The smoothing helper accepts several consuming linear layers. It takes the
per-input-channel maximum over all their weight ranges, combines it with
prepared activation scales, changes the preceding normalization parameters,
and rescales every consumer's weights consistently.

The Llama/Mistral call sites pass Q, K and V together, and separately pass
the FFN gate/up pair together. One Falcon branch groups its fused QKV and
parallel first FFN projection. Joint preparation of a shared activation is
therefore established beyond a single fused-QKV operator.

This is a strong common-preparation baseline for an observer or format policy.
It uses supplied activation scales and a chosen smoothing exponent; it is
not autonomous current-group range selection. The inspection establishes
neither a physical shared quantization buffer nor bitwise equality after
finite weight/normalization changes. Calibration-free preparation, task-level
quality and paid memory/observer costs remain separate comparison axes.
