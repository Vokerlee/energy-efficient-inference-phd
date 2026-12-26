# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can a late correction be cheaper than waiting for the ordinary matrix unit?
- **Known.** [The route curve](../results.md#fixed-and-adaptive-corrections) is exact for additive factors. A second [exchange](../applications.md#context-message-order) alone needs no new hardware.
- **Next.** Compare a concrete quantized epilogue to retaining inputs, replay and the strongest ordinary vector schedule. Include the service of pending outputs and the effect of correlated decisions.
- **Stop.** A low rank does not imply a fast program. Retain the software solution if the same service is already attainable.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Unknown queries force disclosure. | Price the physical schedule. |
| [V2 · Unity](ASSESSMENT.md#v2) | A reply can remove the interaction. | Price the state across it. |
| [V3 · Prediction](ASSESSMENT.md#v3) | The next projection absorbs the update. | Test a change at fixed owners. |
| [V4 · Originality](ASSESSMENT.md#v4) | The bound allows arbitrary binary messages. | Compare legal remapping. |
| [V5 · Application](ASSESSMENT.md#v5) | Fixed routes trade against adaptive ones. | Price the executable options. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
