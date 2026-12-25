# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Which physical path, if any, must change for a real mixed graph?
- **Known.** [Window replay](../applications.md#window-replay) removes an order-independent capacity obstruction if the producer remains available.
- **Next.** With one-shot input, compare required auxiliary traffic for constrained and flexible source orders at the same output.
- **Stop.** Withdraw a hardware requirement if the reader erases the distinction, the request is known or an ordinary program meets it. Do not prescribe an offset or a tolerance to force it.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | A program attains the writer profile. | Challenge the surviving source assumption. |
| [V2 · Unity](ASSESSMENT.md#v2) | A rounded window prices every one-visit order. | Test the required fused receiver. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A different filter passed the frozen coefficient test. | Separate graph transfer from arithmetic checks. |
| [V4 · Originality](ASSESSMENT.md#v4) | Exact FP4 width changes with scale support and access. | Price the same layout in software. |
| [V5 · Application](ASSESSMENT.md#v5) | A local update can narrow replies. | Establish a binding constraint at matched quality. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
