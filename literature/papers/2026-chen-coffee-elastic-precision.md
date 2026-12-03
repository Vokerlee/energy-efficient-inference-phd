# Elastic Precision: Software–Hardware Co-Design of a Mixed-Precision Architecture for Long-Context LLM Inference

- Citation key: `chen2026coffee`.
- Authors: Boyang Chen; Xiao Wu; Haoran Wu; Yiren Zhao.
- Publication: arXiv:2611.00915v1, submitted 2026-10-31.
- Primary source: [versioned full text](https://arxiv.org/html/2611.00915v1).
- Reviewed: 2026-12-02. Focused reading: Sections 3–5, 6.1 and decision-overhead evaluation; no reproduction.

## Mechanism and comparison boundary

Coffee selects both operand widths online using a paired-input error proxy, then controls nested-prefix reads and subarray gating. Moment/error coefficients, precision budgets and scale LUTs use calibration. The proxy assumes independent zero-mean noise; maximum-based estimates avoid per-element squares. INT6 error metadata and banked memories support selection. Evaluation combines RTL synthesis with system modeling.

Our comparison: hardware runtime error-guided selection is established. Distinguish calibration requirements, correlation sensitivity, statistics cost and transform selection; integer estimates alone are insufficient novelty. Published long-context results do not establish benefit on another datapath or compute-bound decoder.


## Statistics and memory-cost refresh — 2026-12-03

Re-read Sections4.1,5.1 and6.4–6.5. The second moment is estimated from the
current maximum using an operator coefficient fitted on calibration groups;
width-specific error coefficients are fitted too. These are empirical estimates,
not conservative bounds on the observed input. Activation/KV estimates accompany
writeback in a dedicated statistics path. Cheap statistics prepared before the
receiving multiplication are therefore already a hardware baseline.

Table4 separates decision logic from HBM statistic traffic; the latter can
exceed the estimator/selection energy. Section6.4 also reports worse short-context
energy efficiency when extra encodings/metadata outweigh read savings. Transfer
requires a complete dataflow and workload denominator. Reusing an existing
normalization statistic could change observation cost and calibration needs,
but that difference alone establishes neither novelty nor a system gain.
