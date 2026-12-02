# AutoEMatic: Runtime-Adaptive Mixed-Precision LLM Inference via Automatic Exponent-Mantissa Refinement

- Citation key: `ramachandran2026autoematic`.
- Authors: Akshat Ramachandran et al.
- Publication: arXiv:2611.10165v1, submitted 2026-11-06; preprint.
- Primary source: [versioned full text](https://arxiv.org/html/2611.10165v1).
- Reviewed: 2026-12-02. Focused reading: Sections 3, 5.1, 6.5 and Appendices E/G; no reproduction.

## Mechanism and comparison boundary

Layer choices use residual-update activity, previous-token entropy and running
moments. Structured additive refinement shares a base representation; activation
masks are selected online. Policy thresholds are online, while reported weight
preparation includes GPTQ calibration. SystemC/HLS synthesis and VCS-calibrated
simulation support hardware evaluation; energy is estimated rather than measured
on silicon. Extended-K execution adds reduction work despite a single GPU GEMM.

Calibration-free policy selection is established prior art. Compare observation
cost, preparation requirements and correction work explicitly. LLM policy signals
do not establish an equivalent controller for compute-bound convolutions.
