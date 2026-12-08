# Optimal Multi-Fidelity Best-Arm Identification

- Citation key: `poiani2024optimalmf`.
- Authors: Riccardo Poiani; Rémy Degenne; Emilie Kaufmann; Alberto Maria Metelli; Marcello Restelli.
- Publication: NeurIPS2024.
- Source: [primary proceedings PDF](https://papers.neurips.cc/paper_files/paper/2024/file/dc9e095f668044e7a0909a4ea3926beb-Paper-Conference.pdf).
- Reviewed:2026-12-09. Status: **focused primary reading**, Sections1–4, especially the model in Section2, Algorithm1 and Theorem4.1. Appendix proofs and numerical results were not independently checked or reproduced.

## Mechanism and relevance

Selects both an alternative and its evaluation fidelity to identify the best
highest-fidelity mean at low total sampling cost and a specified error
probability. The model assumes known evaluation costs and known upper bounds
on fidelity-induced mean bias. Observations belong to a canonical exponential
family. MF-GRAD allocates samples through subgradient optimization, tracking and
a likelihood-ratio stopping rule; the paper proves asymptotic cost optimality
under its assumptions.

This is a strong comparator for any proposed method that allocates simulator
precision to rank hardware or inference alternatives. Adaptive fidelity selection
and a mathematical cost/confidence framework are already established tasks.

## Transfer limits

Guarantees concern identification of a highest-fidelity mean, rather than exact
outputs, controller trajectories or a deterministic error budget for one run.
Unknown, state-dependent arithmetic/control discrepancies cannot silently be
substituted for the supplied bias bounds. A different observation model requires
new analysis; a different neural-network example alone is not a new method.

Do not treat asymptotic optimality as a finite-budget guarantee for every
benchmark. No accelerator, simulator implementation or target energy was
evaluated in this review. A new protocol must identify its precise capability
and compare costs under a common acceptance criterion.
