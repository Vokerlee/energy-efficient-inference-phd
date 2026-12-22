# Information-Theoretic Caching: Sequential Coding for Computing

- Chien-Yi Wang, Sung Hoon Lim and Michael Gastpar.
- [Preprint v2, 27 February 2016](https://arxiv.org/abs/1504.00553v2) · [PDF](https://arxiv.org/pdf/1504.00553v2#page=18).
- Citation key `wang2016sequential`. Focused reading of the static single-user model, Theorem 5 and Corollary 4, pp. 18–20.

## What transfers to a tensor graph?

A common cache depends on the source. A later update depends on both
the source and the requested function. The worst-case update rate uses
the largest conditional entropy across requests, subject to a mutual
information budget for the cache. Reliability is asymptotic for each
request.

For independent uniform blocks the receiver part of the placement
bound follows by summing the conditional entropies. The finite zero-error
construction, a sender that loses access to the source, and the cost of
resolving a maximum before placement are addressed separately in the
[graph comparison](../../notes/core/score-observations-and-placement.pdf).
An arbitrary early partition of requests needs its own implementation.
