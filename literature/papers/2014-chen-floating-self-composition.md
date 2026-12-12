# Robustness Analysis of Floating-Point Programs by Self-Composition

- Citation key: `chen2014floatselfcomposition`.
- Authors: Liqian Chen; Jiahong Jiang; Banghu Yin; Wei Dong; Ji Wang.
- Journal of Applied Mathematics, 2014, article 789213, 12 pages.
- DOI: 10.1155/2014/789213.
- [Primary publisher text](https://onlinelibrary.wiley.com/doi/10.1155/2014/789213).
- Reviewed 13 December 2026: Sections 3.1–3.3 and Section 4 opening/4.1
  prose. Several displayed equations are missing from HTML extraction;
  detailed arithmetic proofs, subsequent optimization and experiments
  were not audited. Metadata checked in the publisher citation block.

## Existing paired-execution foundation

The paper reduces robustness to reachability of a self-composed program
with renamed state. It describes software model checking, symbolic path
conditions and floating-point abstraction using interval linear expressions.
The declared perturbation model changes one input at a time.

Paired paths, numerical control-flow changes and floating-point robustness
are established subjects. This is a mandatory baseline for claims about
approximate simulation preserving a policy comparison. It does not by itself
establish a useful bound on architecture-ranking bias, affordable matrix
observers or calibrated hardware energy. Its stated abstraction assumptions
cannot silently cover unspecified custom accelerator arithmetic. No artifact,
large neural network or reported numerical result was reproduced here.
