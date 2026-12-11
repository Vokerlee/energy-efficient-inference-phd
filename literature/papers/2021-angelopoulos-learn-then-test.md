# Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control

- Citation key: `angelopoulos2021ltt`.
- Authors: Anastasios N. Angelopoulos; Stephen Bates; Emmanuel J. Candès; Michael I. Jordan; Lihua Lei.
- Version read: arXiv:2110.01052v5, record revised 29 September 2022; manuscript displays 3 October 2022. Initial submission: 2021.
- Sources: [primary manuscript](https://arxiv.org/html/2110.01052v5), [arXiv record](https://arxiv.org/abs/2110.01052).
- Reviewed: 2026-12-11. **Focused primary reading**: Sections 1.1 and 2.1–2.3.1, Theorem 1 and Propositions 1–3. Complete proofs and experiments not reproduced.

## Mechanism and comparison boundary

Each fixed candidate predictor receives a hypothesis that its population
risk exceeds the target. Valid p-values and family-wise error control yield
a simultaneously valid candidate set. Selecting a candidate afterward by
another criterion is permitted on that event. Risk need not be monotone in
the candidate parameter, and hypotheses may be dependent.

This is direct prior for finite-candidate risk-controlled selection, including
data-dependent choice after simultaneous validation. Fixed-sequence testing
requires an ordering chosen without inspecting its test data, or suitable
data splitting. The setup uses independent identically distributed calibration
examples and a fixed learned predictor family.

A whole dynamic precision policy can be treated as a candidate only with
its actual end-to-end rollout loss. Per-mode validation does not validate
arbitrary input-dependent switching between modes. The guarantee concerns
population risk with calibration confidence, not every input, arbitrary drift
or hardware arithmetic. Candidate/reference evaluations, observer work and
state must be paid. Generic non-monotone risk validation is therefore not a
new quantization contribution; a useful numerical policy still needs its own
mechanism and evidence.
