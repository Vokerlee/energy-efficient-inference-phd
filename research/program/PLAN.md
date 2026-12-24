# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V3** · [Prediction](ASSESSMENT.md#v3). Which observed quantities can reject unsafe changes of precision before the consuming matrix operation?
- **Known.** [Two representations](../results.md#scale-storage-and-access) preserve the same FP4 values and [feed one projection](../results.md#reuse-and-the-projection-deadline). The wider code meets the deadline with reuse. This settles neither initial conversion error nor device throughput.
- **Next.** Work backwards from a declared downstream observable, including the residual or nonlinear consumer. Test whether the available summaries can separate admissible from inadmissible cases. Use a matched compiler alternative.
- **Stop.** No new layout sweep without a binding deadline or capacity. Do not combine the SDXL work bound and SANA storage evidence into one speed claim.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | The need for late address control depends on the observable tensor. | Allow state shared across targets. |
| [V2 · Unity](ASSESSMENT.md#v2) | A rounded final tensor prices retention and adaptive rereads. | Price a change of representation. |
| [V3 · Prediction](ASSESSMENT.md#v3) | The BF16 storage prediction holds for a trained suffix. | Establish reachability or narrow the interface. |
| [V4 · Originality](ASSESSMENT.md#v4) | Exact FP4 width changes with scale support and access. | Price the same layout in software. |
| [V5 · Application](ASSESSMENT.md#v5) | Seven retained lines can replace a narrower code at one deadline. | Establish a binding device constraint. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
