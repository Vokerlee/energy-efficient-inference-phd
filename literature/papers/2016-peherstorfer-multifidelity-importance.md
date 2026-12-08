# Multifidelity Importance Sampling

- Citation key: `peherstorfer2016mfis`.
- Authors: Benjamin Peherstorfer; Tiangang Cui; Youssef Marzouk; Karen Willcox.
- Publication: Computer Methods in Applied Mechanics and Engineering300,490–509,2016.
- DOI:10.1016/j.cma.2015.12.002.
- Sources: [publisher record](https://doi.org/10.1016/j.cma.2015.12.002); [author manuscript](https://kiwi.oden.utexas.edu/papers/Multifidelity-importance-sampling-Willcox.pdf).
- Reviewed:2026-12-09. Status: **publisher abstract/metadata and author-manuscript opening inspected**. Follow-up PDF retrieval failed; estimator details, support assumptions and proofs were not fully reviewed.

## Mechanism and relevance

Uses a cheap surrogate to construct an importance-sampling distribution, then
evaluates the high-fidelity model for the statistical estimate. The published
abstract states unbiased estimation without a surrogate error bound. Combining
cheap model information with expensive reference evaluations is therefore an
established approach, not novelty merely from using two simulator precisions.

Relevant to reference-budget allocation and trustworthy evaluation of hardware
optimizations. It addresses statistical estimation, rather than bitwise agreement
of every simulated instruction or preservation of individual controller choices.

## Transfer limits

Do not infer a deterministic numerical certificate, a free high-fidelity
evaluation or correctness under an arbitrary sampling distribution. Proposal
support, importance weights and the exact estimator require full-text inspection
before reuse. No method, speedup or neural-network result was reproduced here.
An adaptive hardware-research protocol needs a specific additional mechanism
and comparison against this general multifidelity sampling literature.
