# MLIR Linalg scaled_contract: scale indexing and decomposition

- Citation key: `llvm2026scaledcontract`.
- Publication: LLVM Project documentation; live page accessed 12 December 2026, no release or implementation commit inferred.
- Source: [primary text](https://mlir.llvm.org/docs/Dialects/Linalg/#linalgscaled_contract-linalgscaledcontractop).
- Reviewed: 2026-12-12, full-text focused reading: scaled_contract semantics, affine scale maps and Decomposition subsection; unreproduced.

## Mechanism and comparison boundary

Defines contractions with independently indexed operand scales, including
scalar, per-dimension and block maps. The documented lowering first reduces
indices absent from the scale maps, scales partial results, then reduces the
remaining indices. Internal precision and arithmetic order are not fixed by
that decomposition.

This is existing compiler semantics for scaled partial products. It prevents
claiming generic scale-aware decomposition as new. A runtime test exploiting
particular scale values needs separate support, finite-arithmetic conditions,
packing and cost evidence. The documentation alone proves neither presence
nor absence of such an optimization in LLVM. No compiler was built or tested.
