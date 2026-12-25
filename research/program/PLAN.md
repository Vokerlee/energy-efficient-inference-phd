# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). Which changes of scale protect more than one downstream reader when weights are already quantized?
- **Known.** [Four matched paths](../applications.md#activation-transfer) reject simple transfer of width choices and logit effects. [Fixed codes](../results.md#activation-effects-with-quantized-weights) can transmit peak drift through their scales. The full-network result does not isolate this mechanism.
- **Next.** Derive when a single scale can avoid amplifying upstream perturbations at all required consumers. Check the criterion with stored weights and activations. Price a software implementation of the same calculation.
- **Stop.** A better input norm alone cannot justify new hardware. Preserve a wide residual when the consumer contract requires it.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | The need for late address control depends on the observable tensor. | Allow state shared across targets. |
| [V2 · Unity](ASSESSMENT.md#v2) | A rounded final tensor prices retention and adaptive rereads. | Price a change of representation. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A stable width can hide a change of class. | Test which scale changes reach a reader. |
| [V4 · Originality](ASSESSMENT.md#v4) | Exact FP4 width changes with scale support and access. | Price the same layout in software. |
| [V5 · Application](ASSESSMENT.md#v5) | Seven retained lines can replace a narrower code at one deadline. | Establish a binding device constraint. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
