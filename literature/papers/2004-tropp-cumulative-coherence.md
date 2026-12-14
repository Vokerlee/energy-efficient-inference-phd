# Greed is Good: Algorithmic Results for Sparse Approximation

- Citation key: `tropp2004greedisgood`.
- Joel A. Tropp. IEEE Transactions on Information Theory 50(10),
  2231–2242, 2004. DOI: `10.1109/TIT.2004.834793`.
- [Author preprint](https://tropp.caltech.edu/papers/Tro04-Greed-Good-preprint.pdf),
  [Caltech bibliographic feed](https://feeds.library.caltech.edu/people/Tropp-J-A/combined.html).
- Reviewed 15 December 2026: Section II.B.2, equation (6), Proposition 2.1
  and Lemma 2.3 with its Gershgorin proof. The preprint has a placeholder
  publication header; bibliographic details were checked separately.
  Remaining recovery proofs, algorithms and experiments were not audited.

## Relevant established apparatus

Cumulative coherence sums absolute correlations between one dictionary column
and a selected group, then maximizes over allowed groups. It retains more
information than multiplying maximum pairwise coherence by group size.
The focused lemma connects these sums to conditioning of subdictionary
Gram matrices, under normalized-column assumptions.

This is a direct prior for support-dependent receiver interaction profiles.
Top correlation prefixes and Gershgorin arguments cannot be presented as new
general machinery. Sparse recovery and deterministic precision-order comparison
are different questions: a rounding-specific claim needs its own attainable
error pairs and source-domain proof. Unit normalization must not silently
change the physical weights or activation domain. No hardware observation,
quantizer implementation, runtime saving or neural prevalence was reproduced.
