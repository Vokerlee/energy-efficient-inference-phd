# Rumba: An Online Quality Management System for Approximate Computing

- Citation key: `khudia2015rumba`.
- Authors: Daya S. Khudia; Babak Zamirai; Mehrzad Samadi; Scott Mahlke.
- Publication: ISCA2015; DOI10.1145/2749469.2750371.
- Source: [author-hosted manuscript](https://cccp.eecs.umich.edu/papers/dskhudia-isca15.pdf).
- Reviewed: 2026-12-12. **Focused primary reading**: introduction, Section2.2 and Section3.1/Figure4. Later-section extraction failed; detailed predictor/tuner algorithms and experiments were not audited or reproduced.

## Mechanism and comparison boundary

Rumba combines inexpensive accelerator error predictors with selective precise
CPU re-execution. Offline trainers configure approximation and prediction;
runtime threshold control changes which outputs are recovered. Recovery relies
on replayable computations without side effects, queues and output merging.

Generic hardware quality monitoring, threshold tuning and selective recovery
are therefore prior. Their existence does not establish a calibration-free
activation-precision controller, an anytime risk certificate, or the costs
of tiled matrix recomputation. A comparison must distinguish prepared
predictors from live observations and price retained inputs, state, recovery
and communication. The focused reading establishes this prior mechanism,
not an absence claim about every later extension.
