# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Contribution](ASSESSMENT.md#v1). Can the receiving order alone force auxiliary traffic when the producer can look arbitrarily far ahead?
- **Known.** [Two programs](../results.md#neighboring-reductions) reverse their ranking across reduction contracts. The [producer bound](../results.md#source-order-and-auxiliary-traffic) does not exclude a clever choice of input order.
- **Next.** Derive a lower bound with both endpoint freedoms or give a counterexample. Charge early completion of future results. Match any bound with a program and state whether it requires mandatory packet delivery.
- **Stop.** Do not transfer a bound on an ordered stream to a fused reduction that can summarize early values. Retain the compiler result if the hardware claim fails.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | A row range fixes a traffic law. | Derive the permitted producer order. |
| [V2 · Unity](ASSESSMENT.md#v2) | A rounded window prices every one-visit order. | Test the required fused receiver. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A different filter passed the frozen coefficient test. | Separate graph transfer from arithmetic checks. |
| [V4 · Originality](ASSESSMENT.md#v4) | Output semantics can replace a stencil residency assumption. | Compare graph schedules with the same freedoms. |
| [V5 · Application](ASSESSMENT.md#v5) | Adjacent reductions can reverse the ranking. | Establish a binding interface constraint. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
