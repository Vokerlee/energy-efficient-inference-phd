# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Contribution](ASSESSMENT.md#v1). Which distinctions survive an actual downstream reader, and which state is already paid for by a live branch?
- **Known.** [Three quality targets](README.md#which-activation-result-must-survive) separate an application decision, matrix loss and emulation of a late scale rule. [Approximation](../results.md#distortion-under-limited-early-memory) has a positive error floor on a finite family. [Row splitting](derivations/activation-panel-residency.md) can admit A8 despite a full-panel capacity gap. The [early integer program](../applications.md#causal-activation-scales) has no end-to-end guarantee.
- **Next.** Fix the required reader and access order. Compare retention, another read and early conversion using the same output requirement. Include the strongest program sharing an existing wide activation.
- **Stop.** Do not add a precision sweep or a device operation based on local error alone. If a surviving copy serves the reader on time, price its access before claiming new storage.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | The need for late address control depends on the observable tensor. | Allow state shared across targets. |
| [V2 · Unity](ASSESSMENT.md#v2) | Ordered responses price approximate control. | Relate the bound to a task requirement. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A stable width can hide a change of class. | Test which scale changes reach a reader. |
| [V4 · Originality](ASSESSMENT.md#v4) | Exact FP4 width changes with scale support and access. | Price the same layout in software. |
| [V5 · Application](ASSESSMENT.md#v5) | A first scale can be fixed in 65 bytes. | Validate task quality and binding service. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
