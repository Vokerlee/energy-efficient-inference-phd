# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive which capabilities can be removed from an accelerator for a class of tensor graphs, subject to accuracy, storage and deadline constraints.

## Current decision

- **Focus V4** · [V4-015](history/V4.md#v4-015). Determine how to use key spread and tile centers under a paid attention schedule.
- **Known.** A pre-GEMM range bound certifies local QK format error from query error and key spread. Tile-local widths need centers or an absolute bound before softmax merging.
- **Next.** Price a tiled correction or prove its limitations under a matched output, scale and port contract.
- **Stop.** A local format decision must preserve probability mass across all attended tiles.

## Questions for the defense

| Question | Current answer | Missing evidence |
|---|---|---|
| [V1 · Contribution](history/V1.md#v1-028) | Exact device-choice conditions distinguish command partitioning from internal publication after pricing producer and receiver overhead. | Identify the cross-graph result and the limits of originality. |
| [V2 · Unity](history/V2.md#v2-054) | A change of numeric representation can eliminate an observation order restriction while preserving an exact receiver. | Price the resulting transitions and release service. |
| [V3 · Prediction](history/V3.md#v3-007) | Existing normalizers require a separate check of inverse accuracy, actual reader obligations and availability. | Verify a full independent device-relevant schedule. |
| [V4 · Originality](history/V4.md#v4-015) | Timely key spread can justify a format that magnitude cannot certify; the tiled case exposes a distinct cross-tile obligation. | Construct or reject a paid, exact correction for that obligation. |
| [V5 · Application](history/V5.md#v5-006) | Existing reads can supply an exact residue if both K placement and bank windows permit it. | Price the producer layout and metadata on a real competing route. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
