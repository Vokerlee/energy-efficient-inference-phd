# Feature Hashing for Large Scale Multitask Learning

- Citation key: `weinberger2010featurehash`.
- Authors: Kilian Weinberger; Anirban Dasgupta; Josh Attenberg; John Langford; Alex Smola.
- Version reviewed: arXiv:0902.2206v5, revised 27 February 2010; first submitted 2009.
- Sources: [record](https://arxiv.org/abs/0902.2206); [primary text](https://arxiv.org/html/0902.2206v5).
- Reviewed: 2026-12-11. Focused Section 2, Lemma 2, Theorem 3 and Appendix D; complete Appendix B proof and experiments not audited.

## Mechanism and comparison boundary

Signed hashing sends each coordinate to one bucket. Hashed inner products
are unbiased, with a stated variance law. The corrected norm-concentration
theorem additionally restricts the largest coordinate relative to the norm.
Appendix D explicitly rejects the earlier theorem and proof; use this version.

Sparse probabilistic norm observation is therefore an existing comparator
to dense projections. Its norm is not a deterministic lower bound. Finite
candidate confidence, seed dependence and numerical updates need separate
contracts. One bucket update per coordinate does not guarantee simultaneous
bank service: routing, collisions, reductions and hash state cost hardware.
No numerical budget controller or target-array saving was reproduced.
