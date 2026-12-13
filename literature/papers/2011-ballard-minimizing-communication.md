# Minimizing Communication in Numerical Linear Algebra

- Citation key: `ballard2011minimizing`.
- Grey Ballard; James Demmel; Olga Holtz; Oded Schwartz.
  SIAM Journal on Matrix Analysis and Applications 32(3), 866–901, 2011.
- [DOI](https://doi.org/10.1137/090769156);
  [publication PDF](https://perso.ens-lyon.fr/loris.marchal/docs-data-aware/Ballard_Demmel_Holtz_Schwartz_2011_Minimizing_Communication_Linear_Algebra.pdf).
- Reviewed 13 December 2026: introduction and Section 2, including Lemma 2.1,
  Theorem 2.2 and Corollary 2.3. Later factorization/composition results and
  experiments were not audited or reproduced.

## Existing apparatus and applicable boundary

Communication bounds follow from projection geometry and segments containing
bounded memory traffic. The proof explicitly distinguishes imported/retained
operands from intermediates created and discarded within a segment; the latter
need an additional argument. The theorem has stated computational assumptions.

Word traffic, messages and arithmetic are separate quantities. A tile that fits
in SRAM is therefore not by itself a proof of total traffic or execution time.
The inspected lower bound permits reorderings even without numerical validity:
a restriction to legal finite-arithmetic schedules cannot invalidate a bound
for a containing schedule class, but an attaining schedule needs its own
arithmetic argument. Dynamic compression, physical ports and changed algorithms
must satisfy the model before a bound is transferred. No target energy estimate
was established by this reading.
