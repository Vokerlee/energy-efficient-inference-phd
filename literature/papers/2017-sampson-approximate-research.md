# Closed Problems in Approximate Computing

- Citation key: `sampson2017closed`.
- Author: Adrian Sampson.
- Type: author blog/talk notes, 14 October 2017; opinion, not an experimental paper.
- Source: [primary author text](https://www.cs.cornell.edu/~asampson/blog/closedproblems.html).
- Reading: full short text, especially control overhead and quality enforcement, 2026-12-11.

## Methodological relevance and boundary

The discussion argues for strong conventional baselines, complete control costs and domain-established quality metrics. It criticizes guarantees that assume a deployment input distribution and notes how benchmark-only evaluations can hide weak practical relevance.

For current research, conditional bounds over explicitly generated rounding randomness differ from claims averaged over an assumed input population. That distinction still does not make a local numerical tolerance a meaningful neural-task metric. Likewise, lower arithmetic cost alone does not establish lower whole-system cost.

The title expresses an author's research judgement. It does not prove that every narrower implementation, new architecture or later algorithm is closed. Use it to sharpen experiments and claims, rather than as evidence rejecting entire directions or replacing primary technical comparisons. No performance number or empirical reproduction is attributed to these notes.
