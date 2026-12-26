# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Unity](ASSESSMENT.md#v2). Does a nonlinear graph force communication even when no product or score matrix need be returned?
- **Known.** [Private operands](../results.md#directional-product) give a directional law. A final attention result can identify fewer distinctions than its scores.
- **Next.** Work backwards from the last observable result. Examine the same graph with a different arrival order of the values. Give the compiler arbitrary messages and check against early aggregation.
- **Stop.** A bound that requires materialized scores, one that silently changes the output, or one that ignores access to the common producer does not settle the question.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Read widths follow profile class sizes. | Identify the requirements surviving fusion. |
| [V2 · Unity](ASSESSMENT.md#v2) | A single record serves two paths. | Derive its requirements from the final answer. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A decoder prediction survives skip and ReLU. | Bound transfer to correlated inputs. |
| [V4 · Originality](ASSESSMENT.md#v4) | A directional law survives arbitrary exchange. | Price the observable result after fusion. |
| [V5 · Application](ASSESSMENT.md#v5) | A code narrows a verified line reservation. | Find a binding resource after fusion. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
