# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V4** · [Originality](ASSESSMENT.md#v4). Can a compiler avoid the proposed read interface by computing only the final answer?
- **Known.** [Two widths](../results.md#two-read-widths) are optimal for fixed profiles. [Service](../applications.md#reversible-taps) alone does not establish a hardware need.
- **Next.** Eliminate the prescribed intermediate digits. Give the compiler arbitrary messages and a later read of the stored source. Bound what must be known before a second input disappears. Look for an exact separation and a case where only the compiler wins.
- **Stop.** Compare the result with existing communication and coding tools. A renaming of a message lower bound or another schedule on the same block is insufficient.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Read widths follow profile class sizes. | Identify the requirements surviving fusion. |
| [V2 · Unity](ASSESSMENT.md#v2) | A single record serves two paths. | Derive its requirements from the final answer. |
| [V3 · Prediction](ASSESSMENT.md#v3) | A decoder prediction survives skip and ReLU. | Bound transfer to correlated inputs. |
| [V4 · Originality](ASSESSMENT.md#v4) | Equal ranks and histograms do not fix traffic. | Test deployment after legal compiler rewrites. |
| [V5 · Application](ASSESSMENT.md#v5) | A code narrows a verified line reservation. | Find a binding resource after fusion. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
