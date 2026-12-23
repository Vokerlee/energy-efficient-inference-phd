# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Physical lower bound](ASSESSMENT.md#v1) · [Earlier tradeoff](SERVICE.md#a-tradeoff-across-weight-and-accumulator-orders). When is repeated weight programming unavoidable if the device keeps partial sums local?
- **Known.** In [LTX](../applications.md#temporal-projection) a stable scale removed the need for concurrent correction. Retention helped in a model with room for every active row. A larger graph can force a choice between retaining weights and retaining sums.
- **Next.** Derive a boundary valid across legal compiler orders. Find an attaining schedule or a counterexample. Compare exact reordered integer accumulation with a fixed floating-point order. Distinguish the execution register from spare storage.
- **Stop.** Require a change in the architecture decision under priced weight programming and partial transfers. Avoid more masks or clips until a different decision requires them.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Late read limits can force storage beyond source size. | Separate physical access from computation limits. |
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
