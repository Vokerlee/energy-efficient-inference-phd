# Rethinking Residual Errors in Compensation-based LLM Quantization

- Citation key: `li2026rescomp`.
- Shuaiting Li; Juncan Deng; Kedong Xu; Rongtao Deng; Hong Gu;
  Minghan Jiang; Haibin Shen; Kejie Huang.
- arXiv:2604.07955v1, 9 April 2026.
- [Primary text](https://arxiv.org/html/2604.07955v1).
- Focused reading, 15 December 2026: Section 4.1/equations 9–14 and
  Section 4.2/equations 15–17. Later efficient-update derivations, appendix
  proofs, implementation and experiments were not audited or reproduced.

## Reference and residual semantics

The paper distinguishes the original full-precision calibration target from
outputs formed using already compensated weights. Its residual includes both
input-flow mismatch and the accumulated change to weights. The inspected
formulation therefore already accounts explicitly for intra-layer compensation
history. Treating that history as irrelevant or declaring a newly discovered
kind of propagated error would overlook existing work.

This is calibrated weight optimization, not a certificate preserving another
algorithm's exact rounding trajectory. Reuse requires matching the reference,
available state, objective and preparation costs. A live activation or simulator
application is a separate question, not automatic novelty. No reported quality,
speed or memory result was transferred to the target architecture.
