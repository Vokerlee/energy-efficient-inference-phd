# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). Can a single finite graph force both retained activation information and a correction capability?
- **Known.** [Interface widths](../results.md#simultaneous-interface-widths) solve a continuous problem. [Late rounding](../results.md#fixed-and-adaptive-corrections) prices corrections with a known activation. [Bias service](../applications.md#saturating-projection) assumes specified gates.
- **Next.** Derive both prices on the same integer projection with a late offset. Test whether a sufficient record can actually supply the required corrections.
- **Stop.** No extrapolation across different domains or resources. Keep a separation or a constructive implication with a matching converse.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Unknown queries force disclosure. | Price the physical schedule. |
| [V2 · Unity](ASSESSMENT.md#v2) | The continuous cut law is exact. | Unify state and finite corrections. |
| [V3 · Prediction](ASSESSMENT.md#v3) | The next projection absorbs the update. | Test a change at fixed owners. |
| [V4 · Originality](ASSESSMENT.md#v4) | Local ranks give simultaneous bit rates. | Price the implementation. |
| [V5 · Application](ASSESSMENT.md#v5) | Saturation has a conditional solution. | Establish producer and control costs. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
