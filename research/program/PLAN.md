# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Which part of the regeneration cost survives when a compiler can use groups before the full normalization barrier?
- **Known.** [Residual regeneration](../results.md#regeneration-across-residual-blocks) gives a sharp whole-record schedule. Even the best placement restores far more work than a change of checkpoint can save.
- **Next.** Price the strongest legal alternative with early contributions or partial sums. Identify which hardware action changes the leading cost.
- **Stop.** A timing claim needs ports and workspace. A precision change needs an output contract.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | The need for late address control depends on the observable tensor. | Extend the whole-record law to partial work. |
| [V2 · Unity](ASSESSMENT.md#v2) | A rounded final tensor prices retention and adaptive rereads. | Relate the operator domain to the producer. |
| [V3 · Prediction](ASSESSMENT.md#v3) | The BF16 storage prediction holds for a trained suffix. | Establish reachability or narrow the interface. |
| [V4 · Originality](ASSESSMENT.md#v4) | Exact scaling and tolerated answers have different optima. | Price the encoder against legal alternatives. |
| [V5 · Application](ASSESSMENT.md#v5) | A residual bypass determines the checkpoint choice. | Allow group release or a cheaper recovery path. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
