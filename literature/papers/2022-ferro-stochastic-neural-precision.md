# Neural Network Precision Tuning Using Stochastic Arithmetic

- Citation key: `ferro2022stochasticprecision`.
- Authors/inventors: Quentin Ferro; Stef Graillat; Thibault Hilaire; Fabienne Jézéquel; Basile Lewandowski.
- Publication: NSV 2022/FoMLAS 2022, LNCS 13466, pages 164–186; DOI 10.1007/978-3-031-21222-2_10.
- Source: [primary technical text](https://perso.lip6.fr/Stef.Graillat/papers/nsv-2022.pdf).
- Reviewed: 2026-12-12, full-text focused reading: Introduction and Sections 2.3–2.4; unreproduced.

## Mechanism and comparison boundary

Uses PROMISE to tune trained-network precision under an output-accuracy
requirement. Its discrete stochastic arithmetic repeatedly evaluates operations
with random directed rounding; CADNA stores several realizations and estimates
significant digits. PROMISE searches program precisions using a trial-based
method, rather than a live per-tile hardware controller.

This is relevant prior for precision tuning without assuming a flawless
floating reference. It changes the diagnostic arithmetic and retains multiple
realizations. It is not the proposed observation-only sampling of discarded
bits along an unchanged deterministic RNE computation. Neither distinction
establishes novelty or lower cost; statistical assumptions and all diagnostic
work still require validation. Experiments and the estimator's coverage were
not reproduced.
