# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V3** · [Prediction](ASSESSMENT.md#v3). Can the next matrix consume a global update without any extra transfers?
- **Known.** [Fused rates](../results.md#only-the-fused-answers) price hidden interactions. The [trained context](../applications.md#shared-source-context) by itself separates two placements.
- **Next.** Check the held-out expansion at its output accumulator. Compare the direct and updated graphs at fixed input and output ownership. Distinguish quantized inputs, quantized weights and the rounding of the answer.
- **Stop.** Keep a failed rank or line prediction. Charge replicated weights when changing output ownership. Do not extrapolate the accumulator result through an untested consumer.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | The extra rate can vanish after fusion. | Derive a finite decision. |
| [V2 · Unity](ASSESSMENT.md#v2) | Fusion leaves a restricted interaction. | Price the finite interface. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Shared-source predictions survive a trained readout. | Include the neighboring placements. |
| [V4 · Originality](ASSESSMENT.md#v4) | The bound allows arbitrary binary messages. | Compare legal remapping. |
| [V5 · Application](ASSESSMENT.md#v5) | Two neighboring reads give a program. | Find a binding resource after fusion. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
