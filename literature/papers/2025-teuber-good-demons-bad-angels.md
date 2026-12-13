# Of Good Demons and Bad Angels: Guaranteeing Safe Control under Finite Precision

- Citation key: `teuber2025finitecontrol`.
- Authors: Samuel Teuber; Debasmita Lohar; Bernhard Beckert.
- Publication: FMCAD 2025; DOI `10.34727/2025/isbn.978-3-85448-084-6_12`.
- Sources: [author publication record](https://teuber.dev/publication/fmcad25/), [author paper](https://dlohar.github.io/papers/FMCAD2025.pdf), [preprint](https://arxiv.org/abs/2507.22760).
- Reviewed: 2026-12-13; focused Sections IV-C–IV-E: Definition 3, Theorems 1–2 statements and implementation pathway. Extended proofs, code and experiments not audited or reproduced.

## Established apparatus

The robustness game distinguishes existence of a safe action under perturbations
from safety of every action chosen by an implementation. Theorems 1–2 supply
sufficient real-arithmetic criteria. Section IV-E uses Daisy to synthesize
fixed-point implementations within a proved perturbation budget.

## Comparison boundary

Robust action envelopes and precision synthesis are existing work. Their
quantifiers are a direct baseline for adaptive numerical controllers. The
inspected sections do not establish compact activation-error profiles, a live
matrix-feeder observer or exact resource extrema. A safe available action does
not certify an arbitrary controller's chosen action or cost.
