# One-step convergence of inexact Anderson acceleration for contractive and non-contractive mappings

- Citation key: `xue2022inexactanderson`.
- Author: Fei Xue.
- Publication: Electronic Transactions on Numerical Analysis 55, 285–309 (2022), DOI `10.1553/etna_vol55s285`.
- Source: [primary PDF](https://epub.oeaw.ac.at/0xc1aa5572%200x003d32c8.pdf).
- Reading: assumptions, Algorithm 2, Section 4/Theorem 4.1 and experimental setup, 2026-12-12; full proofs and experiments not reproduced.

## Mechanism and comparison boundary

Approximate map evaluations have errors proportional to the true nonlinear
residual. Decreasing residuals therefore require increasingly accurate
evaluations. Exact map evaluation is not required by the proposed algorithm;
its error condition must be achieved through the approximate evaluator.

The comparison is local to one step with shared recent iterates, not equality
of separately evolving trajectories. Residual-history conditioning affects
allowable inexactness. Assumptions include differentiability and additional
regularity, plus a linear-convergence condition on the exact iteration.
ReLU switching does not automatically satisfy them.

This establishes approximate, progressively refined history acceleration as
prior. It does not specify a live activation-code selector or full accelerator
cost model. A transfer needs a computable defect allowance, finite reductions,
paid failed trials and an explicit final-output contract; generic precision
refinement is not a novelty claim.
