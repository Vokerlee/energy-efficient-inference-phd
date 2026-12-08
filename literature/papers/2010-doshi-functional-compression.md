# Functional Compression Through Graph Coloring

- Citation key: `doshi2010functional`.
- Authors: Vishal Doshi and Devavrat Shah and Muriel Medard and Michelle Effros.
- Publication/version: IEEE Transactions on Information Theory56(8):3901–3917; MIT author manuscript reviewed.
- Source: [primary text](https://www.mit.edu/~medard/2010papers/funccomp.pdf).
- Reviewed: 2026-12-09. Focused primary reading: SectionsI–III, Definition2 and Theorem7. Published metadata verified with MIT repository; proofs not reproduced.

## Mechanism and comparison boundary

Functional compression preserves a requested function rather than the
entire source. A characteristic graph connects source values that some
admissible decoder context distinguishes. Graph coloring and source coding
yield a layered construction; side information and source distributions affect
achievable rates.

Consequently, preserving downstream queries, distinguishability classes and
function-directed coding are established foundations. A quantization-query
carrier needs a distinct format-specific construction or useful synthesis
mechanism, rather than claiming this general principle as new.

The asymptotic distribution-dependent results with vanishing error probability
are not interchangeable with fixed-width, worst-case, zero-error storage.
Their theory does not establish bounded hardware decoder cost, bank access,
packed bus transfers or accelerator energy. No algorithm was reproduced.
