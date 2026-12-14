# TorchLean: rounding error in attention

- Citation key: `torchlean2026attentionrounding`.
- Author: TorchLean contributors; software documentation, not a journal article.
- Version: documentation accessed 2026-12-09; `OnlineSoftmax.lean` inspected at commit `41562cf021e8419ecc57f18065d2d4485a5444a6`.
- Sources: [project documentation](https://lean-dojo.github.io/TorchLean/blueprint/Verification-and-Certificates/Rounding-Error-In-Attention/); [pinned source](https://github.com/lean-dojo/TorchLean/blob/41562cf021e8419ecc57f18065d2d4485a5444a6/TorchLean/Verify/RuntimeApprox/OnlineSoftmax.lean).
- Reviewed: 2026-12-09. Focused documentation and source-declaration reading: `ErrorLaws`, `onlineAverage_error`, `onlineAverage_error_of_le` and configured arithmetic laws. Complete proof dependencies, Lean compilation and native-kernel correspondence were not audited.

## Mechanism and comparison boundary

The documentation distinguishes real-arithmetic schedule equivalence from
finite-arithmetic error bounds for blocked online softmax. The source states
explicit arithmetic/exponential laws, input and range conditions, denominator
allowances and an optional narrower weight-rounding interface. Its generic
rounding premise preserves weights in the interval from zero to one.

Therefore a conditional bound for a declared online attention schedule is
existing work. The inspected declarations do not automatically certify signed
error-feedback weights, arbitrary exp-free code generators, a particular
Tensor Core reduction, or our target accelerator. Each requires checking the
premises and correspondence with the actual operation sequence. A runtime
precision-selection policy and its monitoring/replay costs remain separate
questions.

The inspected file contains no `sorry`, `admit` or `axiom` token. This limited
text check is not a dependency, trust or build audit and does not establish
machine-checked correctness of a deployed kernel. Neither documentation nor
the focused source reading supplies measured energy or operational certificate
tightness. Use the contracts as a strong mathematical comparator rather than
claiming a new contribution merely from adding a rounding bound.

## Focused stored-weight source revisit,13December2026

At the same pinned source, `onlineAverage_stored_error` distinguishes numerator
weight rounding from normalizer rounding and encloses the output near `beta*z`,
with `z` in the input-value interval and a bounded mass ratio. The declaration
`onlineAverage_roundTo_error` sums the stored weights and bounds distance to
that interval. Finiteness, positive-denominator allowance, range and arithmetic
premises are explicit. Source declarations and selected proof text were inspected;
no Lean build, dependency audit or target-kernel correspondence was performed.

## Finite addition bridge revisit, 14 December 2026

At the same pinned revision, [`IEEE754.lean`](https://github.com/lean-dojo/TorchLean/blob/41562cf021e8419ecc57f18065d2d4485a5444a6/TorchLean/Verify/Floats/IEEE754.lean)
(blob `2b14ee51e1903e0bf52129909dbe0bae82f6b527`) contains
`isAddAbsorbed`, `roundAt_add_eq_left_of_isAddAbsorbed` and the
binary32 minimum-subnormal example. The contract connects an **observed**
encoded addition equality to rounded-real addition under capability and
finiteness premises. It does not derive a universal small-operand guard.

The [source documentation](https://github.com/lean-dojo/TorchLean/blob/41562cf021e8419ecc57f18065d2d4485a5444a6/home_page/blueprint/TorchLeanBlueprint/Guide/Ch3_Backend/Floats.lean)
(blob `2893c01a94d45581858e6e0b588a2fff51c2d3ae`) explains operand-dependent
spacing and the bridge. Focused declaration/proof-text reading only; no Lean
execution, dependency audit or verification of our conditional quantization
claims. Generic absorption is established arithmetic, not a new optimization.
