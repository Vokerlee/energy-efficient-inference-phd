# Neural Deep Equilibrium Solvers

- Citation key: `bai2022hyperdeq`.
- Authors: Shaojie Bai; Vladlen Koltun; J. Zico Kolter.
- Publication: ICLR 2022.
- Source: [author PDF](https://vladlen.info/papers/hyperdeq.pdf).
- Reading: Sections 3–4.3, Algorithms 1–2, setup and Appendix A.4, 2026-12-12; unreproduced.

## Mechanism and comparison boundary

HyperDEQ learns an initializer and content-dependent updates from compressed
residual history, extending Anderson acceleration. The underlying equilibrium
model is frozen while the solver is trained.

Training uses prepared reference fixed points, with 60-step Broyden solves in
Appendix A.4. These are numerical references, not automatically exact
solutions. No task labels are needed for this stage, but reference generation
and solver training remain preparation costs.

Adaptive history-based solver control is therefore prior. Anderson's residual
combination is generally a model of the residual at a combined state, not its
exact nonlinear evaluation. Compare new controls against accelerated solvers,
including preparation, history storage and extra map evaluations. The paper
does not validate finite hardware arithmetic or establish runtime activation
precision selection.
