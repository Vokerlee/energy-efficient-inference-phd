# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). Does a real reduction leave the choice of retaining inputs or sums to the compiler?
- **Known.** [Overlap](../results.md#overlap-and-bank-choice) can force a bank change in a priced example. The example allows projection work on either side of the gate.
- **Next.** Trace where a vector statistic gets its data. Contrast an independent gate with a statistic of the projection itself. Include exact replay, ordinary placement and legal changes of representation before claiming a device benefit.
- **Stop.** Require a graph-based choice or a counterexample that rules out the planned specialization. No scaling study based on an unverified dependency.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Two exact bank thresholds hold on the same phased graph. | Establish which graphs actually require the handover. |
| [V2 · Unity](ASSESSMENT.md#v2) | A vector wait can force traffic across all row orders. | Price legal rewrites and the actual receiver. |
| [V3 · Prediction](ASSESSMENT.md#v3) | The gate bound succeeds, the rounded selector fails. | Prove two reachable cases really need different choices. |
| [V4 · Originality](ASSESSMENT.md#v4) | Pooled and additive store summaries lose the completion cost. | Isolate the schedule contribution at matched assumptions. |
| [V5 · Application](ASSESSMENT.md#v5) | A finite bank change beats all fixed splits under a specified global wait. | Establish the actual graph and port conditions. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
