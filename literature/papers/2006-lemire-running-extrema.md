# Streaming Maximum-Minimum Filter Using No More than Three Comparisons per Element

- Citation key: `lemire2006extrema`.
- Daniel Lemire. Nordic Journal of Computing 13(4), 328–339 (2006).
- [Author preprint v5](https://arxiv.org/html/cs/0610046v5), revised 22 March 2007;
  [record and journal metadata](https://arxiv.org/abs/cs/0610046).
- Reviewed 14 December 2026: Introduction, Algorithm 1, Propositions 4.1 and
  4.5 with their proofs, and opening Section 5. Code and experiments not reproduced.

## Mechanism and transfer boundary

Monotone candidate queues maintain running extrema without rescanning every
window. The proof bounds comparisons over the complete stream by `3n`.
An individual update can still remove many queued candidates: this total-work
bound does not establish a three-operation hardware deadline for each input.

This is a stronger observation baseline than independent window reductions.
Source extraction, queue/index storage, update bursts and memory access remain
paid. Numerical observers with extrema of different fields cannot automatically
reuse the combined max/min comparison count for a single scalar stream.
The comparison-model results also do not establish lower bounds for every
finite-alphabet implementation using bit operations or histograms.
