# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). What remains of the exchange when a projection and a shared context contribute only through their sum?
- **Known.** [Two neighboring reads](../results.md#choosing-positions-jointly) determine a program when the projections themselves must be recovered. The [trained context](../applications.md#shared-source-context) shares its input with the value.
- **Next.** Derive the extra communication from hidden input directions after both cross projections, allowing complete fusion. Construct programs and a matching obstruction for repeated tokens.
- **Stop.** A price that adds separate operator costs cannot justify design. Retreat to explicit readout assumptions if cancellation destroys necessity.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Final interactions bound arbitrary messages. | Derive a decision for a common source. |
| [V2 · Unity](ASSESSMENT.md#v2) | The common bound yields a partition. | Handle sums from a shared source. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Shared-source predictions survive a trained readout. | Include the neighboring placements. |
| [V4 · Originality](ASSESSMENT.md#v4) | The bound allows arbitrary binary messages. | Compare legal remapping. |
| [V5 · Application](ASSESSMENT.md#v5) | Two neighboring reads give a program. | Find a binding resource after fusion. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
