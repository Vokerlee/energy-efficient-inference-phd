# The Value Equivalence Principle for Model-Based Reinforcement Learning

- Citation key: `grimm2020valueequivalence`.
- Christopher Grimm; André Barreto; Satinder Singh; David Silver. NeurIPS 2020.
- [Published primary paper](https://papers.nips.cc/paper/2020/file/3bb585ea00014b0e3ebe4c6dd165a358-Paper.pdf),
  [publication record](https://papers.nips.cc/paper_files/paper/2020/hash/3bb585ea00014b0e3ebe4c6dd165a358-Abstract.html).
- Reviewed 13 December 2026: Section 2, Section 3/Definitions 1–2, Section 3.1
  and Section 3.2/Proposition 1 statement. Full proofs, learning procedures and
  experiments were not independently audited or reproduced.

## Existing task-relative model abstraction

Value equivalence requires matching Bellman updates for specified policies and
test functions. Expanding those sets constrains the model class; their spans
matter, so a basis can characterize more tests than its explicit members.

This already formalizes useful model fidelity without complete transition
reconstruction. Calling numerical simulation accurate only for selected decisions
is therefore insufficient novelty. An accelerator application must supply valid
states, costs, test functions and an affordable validation construction. Matching
tests only along a cheap trajectory is not the global operator agreement in the
definition. This reading establishes no native-arithmetic, hardware-cost or
finite experimental guarantee for our models.
