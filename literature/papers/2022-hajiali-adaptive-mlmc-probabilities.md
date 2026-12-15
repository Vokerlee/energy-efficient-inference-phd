# Adaptive Multilevel Monte Carlo for Probabilities

- Citation key: `hajiali2022adaptiveprobabilities`.
- Abdul-Lateef Haji-Ali; Jonathan Spence; Aretha L. Teckentrup.
  SIAM Journal on Numerical Analysis 60(4):2125–2149, 2022.
  DOI `10.1137/21M1447064`.
- [Repository manuscript](https://pure.hw.ac.uk/ws/portalfiles/portal/54260982/hajiali_adaptive_mlmc.pdf).
- Reviewed 15 December 2026: selected Assumptions 1.3–1.4 and 2.6–2.7,
  Proposition 2.8 discussion/proof, Algorithm 3.1 and nearby coupling/work
  discussion; selected Appendix A caveat. Complete proofs and experiments
  were not independently reproduced. Journal-version bytes not compared.

## Existing method and transfer boundary

Refinement near an uncertain threshold is established. Algorithm 3.1 returns
its adaptively refined sample and permits reuse between levels. The analysis
needs approximation moments and a uniform bound on probability near the
normalized threshold. Native finite-value atoms require separate treatment;
convergence of tensor values alone supplies neither condition. A paired
policy-cost claim also needs legitimate trajectories, coupling and a priced
reference correction. No accelerator energy result follows from this paper.
