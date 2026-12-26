# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can a producer use the placement result without assuming the preferred layout is free?
- **Known.** [A trained context](../applications.md#shared-source-context) separates two input layouts at finite error. Changing layouts solely for the operator can cost more than the exchange.
- **Next.** Derive a synthesis rule with the preceding and following layouts fixed. Price conversion, direct distributed aggregation and a change of production together. Preserve both output obligations.
- **Stop.** A single favorable schedule or an asymptotic coefficient alone does not establish an architectural advantage. Identify what the compiler can do on the unchanged device.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Final interactions bound arbitrary messages. | Derive a decision for a common source. |
| [V2 · Unity](ASSESSMENT.md#v2) | Products and a trained nonlinear graph share a bit bound. | Derive the design rule. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Shared-source predictions survive a trained readout. | Include the neighboring placements. |
| [V4 · Originality](ASSESSMENT.md#v4) | The bound allows arbitrary binary messages. | Compare legal remapping. |
| [V5 · Application](ASSESSMENT.md#v5) | A finite placement gap survives fusion. | Price the preceding and following routes. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
