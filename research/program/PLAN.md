# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Graph and hardware](ASSESSMENT.md#v2). When can an upstream vector operation actually feed a transfer-optimal matrix schedule?
- **Known.** [The panel proof](../results.md#matrix-panel-traffic) permits arbitrary input access. [LTX](../applications.md#temporal-projection) prices a retained output when every active row fits. Neither licenses free input reordering.
- **Next.** Derive how a dependency in the producer changes the memory needed to attain a panel schedule. Give both an attaining order and a counterexample to using the isolated panel bound alone.
- **Stop.** Require a choice between storing operands, keeping sums and replaying work that follows from the graph. Defer more individual layer measurements.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Arithmetic order can reverse the panel traffic decision. | Include the constraints on upstream delivery. |
| [V2 · Unity](ASSESSMENT.md#v2) | Late demand changes the optimal arithmetic record. | Verify arithmetic and input assumptions on a domain graph. |
| [V3 · Prediction](ASSESSMENT.md#v3) | The frozen LTX test favors retention over correction. | Check generality beyond one clip and resource model. |
| [V4 · Originality](ASSESSMENT.md#v4) | Common preparation couples the reader subspaces. | Distinguish the shared decision from offline coding. |
| [V5 · Application](ASSESSMENT.md#v5) | Ordinary issues can produce the same compact record. | Does local retention change the best device? |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
