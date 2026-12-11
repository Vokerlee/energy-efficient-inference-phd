# Submodular Surrogates for Value of Information

- Citation key: `chen2015direct`.
- Authors: Yuxin Chen; Shervin Javdani; Amin Karbasi; J. Andrew Bagnell; Siddhartha Srinivasa; Andreas Krause.
- Publication: AAAI 2015, pages 3511–3518; DOI [10.1609/aaai.v29i1.9694](https://doi.org/10.1609/aaai.v29i1.9694).
- Primary: [author PDF](https://las.inf.ethz.ch/files/chen15submsrgtvoi.pdf), [publication record](https://publications.ri.cmu.edu/submodular-surrogates-for-value-of-information).
- Reviewed: 2026-12-12. Focused problem formulation, Equations 1–4, Lemma 1 and Theorem 2 statements; supplementary proofs and experiments unread/unreproduced.

## Mechanism and comparison

DIRECT minimizes acquisition cost subject to bounded terminal decision regret.
A known joint distribution supports posterior inference. Reduction to
overlapping decision regions enables an efficient adaptive-submodular
surrogate and benefit-to-test-cost greedy selection.

Paid observations, decision-specific information and overlapping acceptable
actions are established. The regret concerns utility under the declared
probabilistic model; it is not automatically a sure bound on emitted tensor
error. The inspected cost objective sums test costs rather than minimizing
total test-plus-kernel execution energy.

Numerical controller synthesis must specify its utilities, safety domain,
observation availability and changing computation costs. Renaming hypotheses
as activation states does not establish novelty. Compare [HEC](2014-javdani-hyperedge-cutting.md)
and [metalevel computation selection](2012-hay-selecting-computations.md)
before treating a new stopping rule as an original contribution.
