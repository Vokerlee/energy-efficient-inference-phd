# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can the proposed common record reduce a binding physical resource after the best compiler reuse?
- **Known.** [The grouped code](../results.md#two-read-widths) can retain a reversible 125-byte record but read 41 bytes for every dynamic scale. Decoding involves group ranks and zero positions.
- **Next.** Check the bitwise promise and search for a simpler layout attaining the same line service. Account for staging, bypass rereads, endpoint overlap and a competing direct lane codec.
- **Stop.** A compiler layout matching the service removes the need for that hardware claim. A line advantage without a binding port or decode budget does not justify cycle predictions.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Read widths follow profile class sizes. | Identify the requirements surviving fusion. |
| [V2 · Unity](ASSESSMENT.md#v2) | A single record serves two paths. | Identify the binding resource for both. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A decoder prediction survives skip and ReLU. | Bound transfer to correlated inputs. |
| [V4 · Originality](ASSESSMENT.md#v4) | Equal ranks and histograms do not fix traffic. | Test deployment after legal compiler rewrites. |
| [V5 · Application](ASSESSMENT.md#v5) | One residual input excludes 84 KiB. | Compare exact designs at equal service. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
