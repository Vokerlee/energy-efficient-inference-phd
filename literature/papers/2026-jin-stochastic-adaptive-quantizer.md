# Precision As You Need: Stochastic Computing Is a Dense Adaptive Quantizer

- Citation key: `jin2026precisionasyouneed`.
- Authors: Haoran Jin; Kangqi Zhang; Jirong Yang; Barry Lyu; Qiuyi Ding; Ruijie Gao; Nathan Bleier.
- Version: arXiv2609.32922v1,26September2026.
- Source: [primary text](https://arxiv.org/html/2609.32922v1).
- Reviewed: 2026-12-06. **Focused primary reading**, §§3–4.4,5.1 and AppendixA.2; unreproduced.

## Mechanism and boundary

Stream length controls stochastic multiplication precision. Runtime row maxima
select lengths through **offline-fitted thresholds**, indexed by operator,
timestep and depth. Teacher replays fit the budgeted assignment; classification
also retains prepared sensitive full-precision operators. Residual compensation
uses fitted matrices and additional products.

Thus calibration-free runtime selection remains distinct from this mechanism.
GPU emulation accelerates investigation; its timing is not hardware timing.
Gate synthesis and cited accelerators do not validate a new complete target.
Equal summed stream lengths alone do not price memory, row synchronization,
setup, compensation or accumulation. Those costs and the strong fixed-length
control remain necessary when evaluating precision adaptation.
