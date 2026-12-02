# Elastic Precision: Software–Hardware Co-Design of a Mixed-Precision Architecture for Long-Context LLM Inference

- Citation key: `chen2026coffee`.
- Authors: Boyang Chen; Xiao Wu; Haoran Wu; Yiren Zhao.
- Publication: arXiv:2611.00915v1, submitted 2026-10-31.
- Primary source: [versioned full text](https://arxiv.org/html/2611.00915v1).
- Reviewed: 2026-12-02. Focused reading: Sections 3–5, 6.1 and decision-overhead evaluation; no reproduction.

## Mechanism and comparison boundary

Coffee selects both operand widths online using a paired-input error proxy, then controls nested-prefix reads and subarray gating. Moment/error coefficients, precision budgets and scale LUTs use calibration. The proxy assumes independent zero-mean noise; maximum-based estimates avoid per-element squares. INT6 error metadata and banked memories support selection. Evaluation combines RTL synthesis with system modeling.

Our comparison: hardware runtime error-guided selection is established. Distinguish calibration requirements, correlation sensitivity, statistics cost and transform selection; integer estimates alone are insufficient novelty. Published long-context results do not establish benefit on another datapath or compute-bound decoder.
