# A Stochastic Computing Sigma-Delta Adder Architecture for Efficient Neural Network Design

- Citation key: `temenos2023scsd`.
- Nikos Temenos; Paul P. Sotiriadis.
- IEEE JETCAS 13(1), 285–294, 2023; DOI `10.1109/JETCAS.2023.3243950`.
- [Primary PDF](https://circuits.ece.ntua.gr/documents/journals/A_Stochastic_Computing_Sigma-Delta_Adder.pdf),
  [IEEE editorial metadata](https://ieee-cas.org/post/news/jetcas-spotlight-articles-2023).
- Reviewed 15 December 2026: indexed primary abstract/introduction and
  Figure 1–2/Markov-model opening excerpts, printed pages 285–287.
  Direct PDF reading failed, including TLS verification in a bounded fallback.
  Full transition equations, proofs and experiments remain unaudited.

## Established mechanism and transfer boundary

The disclosed adder combines weighted stochastic streams and a first-order
digital sigma-delta stage. Its single-bit output supports composition with
stochastic finite-state nonlinear circuits. Markov-chain analysis supplies
output-moment and convergence claims.

Finite-state sigma-delta neural arithmetic and compositional stochastic
models therefore precede any proposed general framework. The accessible
passages do not establish minimal deterministic state under changing steps,
pathwise nearest-even equivalence or a cheap activation observer. Their
absence from these excerpts is not proof of novelty. Stochastic stream
encoding differs from native BF16/FP8 matrix operands; no area, latency or
energy result is transferred to the current accelerator.
