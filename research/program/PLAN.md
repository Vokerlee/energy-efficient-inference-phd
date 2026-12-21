# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V4** · [Cumulative answer](ASSESSMENT.md#v4). Identify a constructive graph-level guarantee beyond known representation rewrites.
- **Known.** The [affine control](derivations/affine-baseline-equivalence.md) reproduces the candidate's payload and direct-origin execution. Live centering also has prior art. The candidate remains a correctness construction, not a new compression mechanism.
- **Next.** Reassess the general synthesis question: what does the method derive about feasible representation, materialization and service that applying known rewrites does not? A precise guarantee and comparison must precede another case.
- **Stop.** No recentering sweep or extra scheduling lemma without that distinction. Optional metadata reduction is unpriced, not automatically negligible or beneficial.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Conditional bounds and constructions exist. | Identify the central original result. |
| [V2 · Unity](ASSESSMENT.md#v2) | One causal execution must satisfy numerical and resource obligations. | Derive a constructive guarantee beyond the matched affine control. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Conditional failures and archive counterexamples exist. | Independently test a frozen consequence of the general rule. |
| [V4 · Originality](ASSESSMENT.md#v4) | Dissertation-level priority remains open. | Compare the precise central claim with the nearest framework. |
| [V5 · Application](ASSESSMENT.md#v5) | Several conditional device choices are available. | Derive and fully price one class-level architecture decision. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
