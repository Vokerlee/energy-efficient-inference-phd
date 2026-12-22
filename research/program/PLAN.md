# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Cumulative answer](ASSESSMENT.md#v2). Establish which graph obligations warrant a specialized device at matched quality and deadlines.
- **Known.** [Shared reads](../results.md#reading-before-release) can make a fixed order optimal. [Precision patterns](../results.md#precision-and-issue-order) can force different orders even with arbitrary compression. The separation requires late coefficients and simultaneous live tensors.
- **Next.** Determine whether the graph and its deadlines force those conditions after the compiler may move either branch. Compare producing the coefficients early, admitting the other tensor later and changing the issue order at runtime. Derive which capability changes feasibility.
- **Stop.** A legal fixed schedule bypassing the overlap defeats this argument for that class. Require an unavoidable conflict before proposing a device extension or opening a measurement series.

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
