# Feedback Refinement Relations for the Synthesis of Symbolic Controllers

- Citation key: `reissig2017feedback`.
- Authors: Gunther Reissig; Alexander Weber; Matthias Rungger.
- Publication: IEEE Transactions on Automatic Control 62(4), 1781–1796, 2017; DOI 10.1109/TAC.2016.2593947.
- Inspected version: [arXiv 1503.03715v3](https://arxiv.org/pdf/1503.03715v3), 2 January 2017; journal metadata follows the [author-submitted record](https://arxiv.org/abs/1503.03715v3).
- Reviewed: 2026-12-14. Introduction, Section IV discussion, Definition V.2 and Theorems V.4–V.5 statements; full proofs, synthesis algorithms and software not audited.

## Established mechanism and comparison boundary

Feedback refinement supports controller realization from symbolic state
information through a static quantizer. The paper distinguishes this from
relations whose concrete realization can require exact state or greater
controller complexity. It supplies sufficient and necessary behavioral
conditions for the declared architecture.

Thus abstract-action realizability and restricted observation interfaces are
existing theory. A numerical application still needs specific arithmetic,
payload/version bindings and priced observation, routing and memory operations.
Adding these names alone does not establish a new refinement framework or
target-device energy result.
