# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Cumulative answer](ASSESSMENT.md#v1). Identify the central constructive result linking receiver accuracy, mandatory reads and feasible execution.
- **Known.** [One deadline](../results.md#one-output-deadline) can force [different orders](../results.md#precision-and-issue-order). [Collective error](../results.md#collective-error) extends the separation to individually negligible contributions. Moving a transformation to the receiving side can remove the need for adaptation.
- **Next.** State a single decision problem for a defined graph class. Compare retaining a summary, changing issue order and moving a transformation under one error and service contract. Identify which part of the decision follows from the combined argument and which steps reuse established tools.
- **Stop.** A list of compatible lemmas is insufficient. Require a test that eliminates a design or produces a feasible one. Do not extend the example by another parameter sweep.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Conditional bounds and constructions exist. | Identify the central original result. |
| [V2 · Unity](ASSESSMENT.md#v2) | One causal execution must satisfy numerical and resource obligations. | Show which structural assumptions transfer to a domain. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Conditional failures and archive counterexamples exist. | Independently test a frozen consequence of the general rule. |
| [V4 · Originality](ASSESSMENT.md#v4) | Dissertation-level priority remains open. | Compare the precise central claim with the nearest framework. |
| [V5 · Application](ASSESSMENT.md#v5) | Several conditional device choices are available. | Price the proposed precision path against legal alternatives. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
