# Bit-Accurate Modeling of GPU Matrix Multiply-Accumulate Units: Demystifying Numerical Discrepancy and Accuracy

- Citation key: `xie2026mmasimv3`.
- Authors: Peichen Xie; Shuotao Xu; Yang Wang; Fan Yang; Mao Yang.
- Version: arXiv2511.10909v3, 28September2026.
- Source: [primary text](https://arxiv.org/html/2511.10909v3).
- Reviewed: 2026-12-09. Primary SectionsIII-C/D and IV-A/TableII; model algorithms and artifact not fully audited or reproduced.

## Mechanism and comparison boundary

MMA-Sim already includes GPU acceleration, reporting more than10×
speedup for its reference simulation workload. A GPU port of exact arithmetic
simulation alone is consequently not an unimplemented capability.

The model family distinguishes FMA, flush-to-zero multiplication/addition and
several exact or truncated multioperand accumulation contracts. A sequential
IEEE binary32 sum cannot stand in for every matrix instruction. CLFP combines
automated probing/verification with manual model construction and new tests.

Keep this expanded title and author list separate from the
[v1 record](2025-xie-mma-sim.md). Reported performance is host simulator
performance, not target accelerator throughput. No implementation was run.

## Probing scope refresh — 2026-12-09

Primary §III-A already probes arithmetic features and revises models from
failing inputs. Step 5 still involves human work; automating case reduction is
an explicitly proposed extension. Generic constructive probing or automating
that workflow alone is not an unexamined research direction.

## Dense arithmetic model refresh — 2026-12-10

Primary Algorithm 5/7 and Table II specify Ada Lovelace FP16/FP32 as eight-product
T-FDPA stages, 24 fractional alignment bits, raw product exponents and FP32
toward-zero retirement. A larger dense K therefore has multiple rounding
boundaries. This existing model predicts zero-expanded versus compact reduction
differences; that phenomenon is not a new floating-point law. Sparse operand
selection still needs its own validated mapping. No sparse artifact inspection
or universal sparse/dense equivalence proof was performed here.

## Artifact refresh — 2026-12-11

Focused source inspection at commit
[`b953d7401f7c00a4ad01fedaaeed033734c11fff`](https://github.com/microsoft/MMA-Sim/tree/b953d7401f7c00a4ad01fedaaeed033734c11fff):
README, T-FDPA helpers and dispatch, TPU FDP arithmetic and TPU interface.
No package was installed, imported or run; hardware equivalence tests and
the complete artifact remain unaudited.

- [T-FDPA source](https://github.com/microsoft/MMA-Sim/blob/b953d7401f7c00a4ad01fedaaeed033734c11fff/src/mmasim/mmasim/arithmetic/fdpa.py)
  explicitly aligns/truncates products and the carried accumulator, then retires
  each chunk. Its power-of-two helper deliberately uses binary64; a comment
  notes that selecting a narrower carrier would require a data-dependent check.
- [TPU arithmetic](https://github.com/microsoft/MMA-Sim/blob/b953d7401f7c00a4ad01fedaaeed033734c11fff/src/mmasim/mmasim/arithmetic/fdp.py)
  and [interface](https://github.com/microsoft/MMA-Sim/blob/b953d7401f7c00a4ad01fedaaeed033734c11fff/src/mmasim/mmasim/tpu/sim.py)
  now include BF16 and FP8 models. In the FP8 path, p9 partial/carry rounding is
  distinct from FP32 storage. Optional C is an external merge after the MXU
  result, not an initial systolic carry. Do not treat the paper's future TPU
  extension as absent from the current source.

Neither the inspected paper Section III-D nor these inspected code paths
establishes a pre-GEMM state/range equivalence selector. This bounded inspection
does not prove absence across the artifact, its history or other work. Exact
filtering and conditional arithmetic choices are already prior art; any proposed
shortcut still needs a specific reference contract and paid-cost comparison.
