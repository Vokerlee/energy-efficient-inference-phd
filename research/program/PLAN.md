# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V5** · [Application](ASSESSMENT.md#v5). Can a vector-to-matrix interface exploit earlier input release without assuming a free change of layout or precision?
- **Known.** [Sharing weights](../results.md#matrix-panel-traffic) and [sharing inputs](../results.md#opening-shared-projections) constrain different axes of a contraction. Their independent minima need not fit one graph.
- **Next.** Work from an existing graph. Determine the real last reader, allowed compiler transformations, competing memory layouts, fixed arithmetic and cost of moving or regenerating data. Seek one device decision or a reason to reject it.
- **Stop.** Require the application to change a physical resource choice against a compiler allowed to wait, fuse or reorder. Avoid measuring a new layer solely to restate a bound.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Arithmetic order can reverse the panel traffic decision. | Include the constraints on upstream delivery. |
| [V2 · Unity](ASSESSMENT.md#v2) | Shared inputs pin memory until the last sum starts. | Verify the actual producer and arithmetic contract. |
| [V3 · Prediction](ASSESSMENT.md#v3) | The frozen LTX test favors retention over correction. | Check generality beyond one clip and resource model. |
| [V4 · Originality](ASSESSMENT.md#v4) | Common preparation couples the reader subspaces. | Distinguish the shared decision from offline coding. |
| [V5 · Application](ASSESSMENT.md#v5) | Ordinary issues can produce the same compact record. | Does local retention change the best device? |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
