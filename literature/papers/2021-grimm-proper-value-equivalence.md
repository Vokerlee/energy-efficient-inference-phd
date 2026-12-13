# Proper Value Equivalence

- Citation key: `grimm2021propervalue`.
- Christopher Grimm; André Barreto; Gregory Farquhar; David Silver; Satinder Singh.
- NeurIPS 2021: [publication record](https://proceedings.neurips.cc/paper_files/paper/2021/hash/400e5e6a7ce0c754f281525fae75a873-Abstract.html),
  [published primary paper](https://proceedings.neurips.cc/paper_files/paper/2021/file/400e5e6a7ce0c754f281525fae75a873-Paper.pdf).
- Reviewed 13 December 2026: Section 2; Section 3/Definition 1 and Propositions
  1–5 statements; Section 4 loss definitions and value-acquisition cost discussion.
  Appendix proofs, later MuZero analysis, approximation bounds and experiments
  were not independently audited or reproduced.

## Existing value-preserving model class and its premises

Proper value equivalence preserves policy value functions while allowing
different transition dynamics. The paper relates it to Bellman tests using
the corresponding true value functions and establishes sufficient model classes
for optimal planning. The inspected statements use a discounted MDP setting;
closure assumptions and policy sets must be retained.

The paper explicitly discusses obtaining the needed value functions and their
computational burden. Thus neither ignoring irrelevant dynamics nor noting
that value acquisition is expensive is a missing general abstraction by itself.
For numerical simulators, common states, legitimate reference trajectories,
continuation tests and their affordable acquisition remain concrete obligations.
Finite-horizon cost comparisons or tests on sampled cheap states do not inherit
these global results without their own argument.
