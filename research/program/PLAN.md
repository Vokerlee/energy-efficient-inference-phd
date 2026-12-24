# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can an unavoidable transfer change completion when matrix work and DMA overlap?
- **Known.** [Graph release](../results.md#graph-release) gives a traffic optimum under free row order. [Switchable storage](../results.md#switchable-storage) gives a time gain on a blocking device.
- **Next.** Price reads and writes on opposite sides of the actual release. Allow advance work and choose the best fixed placement, including ordinary staging. Require a feasible switched schedule with the same resources.
- **Stop.** Separate a strict time gain after handover from a traffic-only result. Do not select hardware from byte counts alone.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Two exact bank thresholds hold on the same phased graph. | Establish which graphs actually require the handover. |
| [V2 · Unity](ASSESSMENT.md#v2) | A vector wait can force traffic across all row orders. | Price legal rewrites and the actual receiver. |
| [V3 · Prediction](ASSESSMENT.md#v3) | The gate bound succeeds, the rounded selector fails. | Prove two reachable cases really need different choices. |
| [V4 · Originality](ASSESSMENT.md#v4) | Pooled and additive store summaries lose the completion cost. | Isolate the schedule contribution at matched assumptions. |
| [V5 · Application](ASSESSMENT.md#v5) | Source retention can outperform keeping every intermediate. | Justify a hardware change beyond the staged control. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
